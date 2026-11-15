"""Application ingest composition over the existing classifier/storage boundary."""
from contextlib import contextmanager
from dataclasses import dataclass
import hashlib
from pathlib import Path
import time

from ck3chronicle import harvester
from ck3chronicle.runtime_logging import event, get_logger
from . import catalog, contracts
from .aggregation import RecordAccumulator
from .capture_access import CaptureBusyError, capture_access, capture_time, completed_directory, regular_file
from .domain import RunAccounting, ReviewMetadata, RunResult
from .model import read_json
from .playsets import PlaysetError, stored_playset
from .repository import DuplicateRunError
from .request_handler import COMPLETED, NOT_COMPLETED, HandlerClient
from .review import ReviewWriter
from .schema import encode

logger = get_logger('preparation')


class IngestInputError(ValueError):
    """Invalid or changing input; protected evidence remains in place."""


@dataclass(frozen=True)
class IngestResult:
    status: str
    run_id: str | None = None
    log_sha256: str | None = None
    capture_directory: Path | None = None
    stored: RunResult | None = None
    warnings: tuple[str, ...] = ()
    error: str | None = None
    exception_class: str | None = None
    details: dict | None = None


def application_revision() -> str:
    """Fingerprint actual application source, including dirty/installed code."""
    root = Path(__file__).resolve().parents[1]
    sources = {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
               for p in sorted(root.rglob('*.py'))}
    return 'application-source-sha256:' + hashlib.sha256(encode(sources).encode('ascii')).hexdigest()


def _protect_manual(path: Path, captures_root: Path) -> Path:
    """Use capture's paired-log/playset producer for an explicit manual input."""
    from ck3chronicle import config
    regular_file(path)
    if path.stat().st_size == 0:
        raise IngestInputError('manual error log is empty')
    return harvester.protect_manual_log(path, captures_root,
        roots={key: getattr(config, key) for key in ('ROOT_GAME', 'ROOT_STEAM', 'ROOT_LOCAL_MODS')})


def _early_playset_source(directory, metadata, value):
    """Authenticate Watcher's protected early context without re-extracting it."""
    source = metadata['playset_source']
    fields = {'kind', 'session_id', 'process', 'observed_at', 'captured_at',
              'debug_log', 'debug_log_sha256'}
    if not isinstance(source, dict) or set(source) != fields or source['kind'] != 'early_session':
        raise PlaysetError('invalid early playset source')
    if (not isinstance(source['session_id'], str) or not source['session_id']
            or source['session_id'] != metadata.get('session_id')
            or source['observed_at'] != metadata.get('session_observed_at')):
        raise PlaysetError('early playset session/observation mismatch')
    process = source['process']
    if (not isinstance(process, dict) or process != metadata.get('process')
            or type(process.get('pid')) is not int or process['pid'] <= 0
            or not isinstance(process.get('image_name'), str) or not process['image_name']
            or type(process.get('started_ns')) is not int or process['started_ns'] <= 0):
        raise PlaysetError('early playset process identity mismatch')
    if (source['captured_at'] != value['captured_at']
            or not capture_time(source['observed_at']) <= capture_time(source['captured_at'])
                   <= capture_time(metadata.get('captured_at'))):
        raise PlaysetError('early playset capture time mismatch')
    if (source['debug_log'] != 'playset-source/debug.log'
            or source['debug_log_sha256'] != value['debug_log_sha256']):
        raise PlaysetError('early playset debug source mismatch')
    # Resolve the fixed directory as well as each file: regular_file alone does
    # not reject an intermediate directory junction outside the capture.
    protected = completed_directory(directory / 'playset-source')
    evidence = read_json(regular_file(protected / 'evidence.json').read_bytes())
    if (not isinstance(evidence, dict)
            or any(evidence.get(key) != source[key] for key in fields)
            or evidence.get('members') != value['members']):
        raise PlaysetError('early playset protected evidence mismatch')
    return regular_file(protected / 'debug.log')


def _read_playset(directory, metadata, digest):
    path = directory / 'playset.json'
    if not path.exists() and not path.is_symlink():
        return None
    try:
        value = read_json(regular_file(path).read_bytes())
        if value is None:
            raise PlaysetError('completed playset must be an object')
        stored_playset(value, error_log_sha256=digest)
        if 'playset_source' in metadata:
            debug = _early_playset_source(directory, metadata, value)
        else:
            if value['captured_at'] != metadata.get('captured_at'):
                raise PlaysetError('playset capture time mismatch')
            debug = regular_file(directory / 'debug.log')
        if harvester.hash_file(debug) != value['debug_log_sha256']:
            raise PlaysetError('playset debug-log hash mismatch')
        return value
    except (OSError, ValueError, UnicodeError) as exc:
        raise PlaysetError(f'{path}: {exc}') from exc


def ingest(database: Path, *, capture_directory: Path | None = None,
           error_log: Path | None = None, captures_root: Path | None = None,
           package_id: str | None = None) -> IngestResult:
    """Submit to the shared handler and wait for a three-state terminal result.

    database is the exact existing SQLite file. Admission failures raise directly;
    accepted request failures return NOT_COMPLETED with ordinary error information.
    For nonblocking application use, HandlerClient.submit('ingest', arguments).
    """
    client = HandlerClient(database)
    ref = client.submit('ingest', dict(capture_directory=capture_directory,
        error_log=error_log, captures_root=captures_root, package_id=package_id))
    return ingest_result(client.result(ref))


def ingest_result(outcome) -> IngestResult:
    """Decode the ingestion value returned by a request reference."""
    if outcome.value is None:
        directory = (outcome.details or {}).get('capture_directory')
        return IngestResult(outcome.status, capture_directory=Path(directory) if directory else None,
                            warnings=tuple((outcome.details or {}).get('warnings', ())),
                            error=outcome.error, exception_class=outcome.exception_class, details=outcome.details)
    value = dict(outcome.value)
    if value['capture_directory']:
        value['capture_directory'] = Path(value['capture_directory'])
    value['warnings'] = tuple(value['warnings'])
    if value['stored']:
        stored = value['stored']
        value['stored'] = RunResult(**dict(stored, accounting=RunAccounting(**stored['accounting']),
                                          review=ReviewMetadata(**stored['review'])))
    return IngestResult(**value)


def _duplicate(run_id, digest, directory, warnings=()):
    return IngestResult(NOT_COMPLETED, run_id, digest, directory,
                        warnings=(*warnings, f'complete log already stored as {run_id}; duplicate ingestion not completed'))


def _complete_run_playset(database_call, stopping, *, run_id, capture_directory):
    """Explicit owner repair: attach a verified pair to a Run lacking a playset.

    Does not reprocess diagnostics, replace known membership, or run implicitly
    on duplicate ingestion. Only the handler's worker mutates stored metadata.
    """
    directory = completed_directory(capture_directory)
    with _wait_for_capture(directory, stopping):
        run = database_call('get_run', dict(run_id=run_id))
        if run is None:
            raise IngestInputError('unknown Run for playset completion')
        digest = harvester.hash_file(regular_file(directory / 'error.log'))
        if digest != run['log_sha256']:
            raise IngestInputError('playset completion error log differs from the stored Run')
        metadata = read_json(regular_file(directory / 'capture-metadata.json').read_bytes())
        if not isinstance(metadata, dict):
            raise IngestInputError('capture metadata must be an object')
        playset = _read_playset(directory, metadata, digest)
        if playset is None:
            raise IngestInputError('playset completion requires a protected debug log and playset.json')
        return database_call('complete_run_playset', dict(run_id=run_id,
            playset=playset, capture_directory=str(directory)))


@contextmanager
def _wait_for_capture(directory, stopping):
    waiting = None
    while True:
        access = capture_access(directory)
        try:
            access.__enter__()
            break
        except CaptureBusyError:
            if waiting is None:
                waiting = time.monotonic()
                event(logger, 'capture_wait_started', capture_directory=str(directory))
            if stopping.wait(.05):
                raise RuntimeError('handler shut down while waiting for capture')
    try:
        if waiting is not None:
            event(logger, 'capture_wait_resumed', capture_directory=str(directory),
                  elapsed_seconds=time.monotonic() - waiting)
        yield
    finally:
        access.__exit__(None, None, None)


def _ingest(database_call, stopping, *, capture_directory=None, error_log=None,
            captures_root=None, package_id=None) -> IngestResult:
    """Handler preparation only; all repository work uses its database queue."""
    started = time.monotonic()

    def prepared(directory):
        event(logger, 'preparation_completed',
              **({'capture_directory': str(directory)} if directory else {}),
              elapsed_seconds=time.monotonic() - started)

    if (capture_directory is None) == (error_log is None):
        raise IngestInputError('supply exactly one of capture_directory or error_log')
    if capture_directory is not None and captures_root is not None:
        raise IngestInputError('captures_root is only used to protect a manual input')
    if error_log is not None:
        path = Path(error_log).absolute()
        if path.name == 'error.log' and (path.parent / 'capture-metadata.json').exists():
            capture_directory = path.parent
        else:
            digest = harvester.hash_file(regular_file(path))
            existing = database_call('find_run_by_log_hash', dict(log_sha256=digest))
            if existing:
                prepared(None)
                return _duplicate(existing['run_id'], digest, None)
            if captures_root is None:
                raise IngestInputError('unprotected manual input requires captures_root')
            capture_directory = _protect_manual(path, captures_root)
    directory = completed_directory(capture_directory)
    warnings = ()
    try:
        with _wait_for_capture(directory, stopping):
            path = regular_file(directory / 'error.log')
            if path.stat().st_size == 0:
                raise IngestInputError('captured error log is empty')
            digest = harvester.hash_file(path)
            existing = database_call('find_run_by_log_hash', dict(log_sha256=digest))
            if existing:
                prepared(directory)
                return _duplicate(existing['run_id'], digest, directory)
            try:
                metadata = read_json(regular_file(directory / 'capture-metadata.json').read_bytes())
                if not isinstance(metadata, dict):
                    raise ValueError('capture metadata must be an object')
            except (OSError, ValueError) as exc:
                raise IngestInputError(str(exc)) from exc
            warnings = tuple(f'{key}: {metadata[key]}' for key in
                ('debug_capture_failure', 'playset_capture_failure', 'playset_metadata_warnings')
                if metadata.get(key))
            for warning in warnings:
                event(logger, 'ingestion_warning', level='WARNING',
                      capture_directory=str(directory), message=warning)
            try:
                playset = _read_playset(directory, metadata, digest)
            except PlaysetError as exc:
                # Owner policy: the error log remains independently useful.
                # Preserve supplied JSON, expose the problem and store unknown
                # playset availability through the existing canonical model.
                warnings = (*warnings, str(exc))
                event(logger, 'ingestion_warning', level='WARNING',
                      capture_directory=str(directory), message=str(exc))
                playset = None
            classifier = catalog.load_selected_classifier(package_id=package_id)
            lineage = contracts.run_lineage(classifier.package,
                                            application_revision=application_revision())
            lineage.update(model_schema_version=classifier.package.manifest['model_schema_version'],
                           package_schema_version=classifier.package.manifest['schema_version'])
            raw = classifier.read_log(path)
            if hashlib.sha256(raw.source.data).hexdigest() != digest:
                raise IngestInputError('error log changed between hashing and parsing')
            definitions = contracts.materialize_definitions(classifier.package)
            accumulator = RecordAccumulator()
            writer = ReviewWriter(raw)
            for result in classifier.classify_raw(raw):
                if stopping.is_set():
                    raise RuntimeError('handler shut down during preparation')
                writer.observe(result)
                if result.disposition == 'record':
                    definition = definitions[result.selected.template_id]
                    accumulator.add(definition, contracts.prepare_record(definition, result))
            records = accumulator.records()
            prepared(directory)
            try:
                stored = database_call('write_run', dict(log_sha256=digest, facts=metadata, lineage=lineage,
                    records=records, review_writer=writer, playset=playset))
            except DuplicateRunError as exc:
                return _duplicate(exc.existing_run_id, digest, directory, warnings)
            return IngestResult(COMPLETED, stored.run_id, digest, directory, stored, warnings)
    except Exception as exc:
        setattr(exc, 'capture_directory', directory)
        setattr(exc, 'warnings', warnings)
        raise
