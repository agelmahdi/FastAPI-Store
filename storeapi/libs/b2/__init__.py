import logging
from functools import lru_cache

try:
    import b2sdk.v2 as b2
except ModuleNotFoundError:  # pragma: no cover - optional dependency for tests
    b2 = None

from storeapi.config import config

logger = logging.getLogger(__name__)


@lru_cache()
def b2_api():
    logger.debug("Creating and authorizing B2 API")
    if b2 is None:
        raise RuntimeError(
            "b2sdk is not installed. Install 'b2sdk' to use B2 features."
        )

    info = b2.InMemoryAccountInfo()
    b2_api = b2.B2Api(info)

    b2_api.authorize_account("production", config.B2_KEY_ID, config.B2_APPLICATION_KEY)
    return b2_api


@lru_cache()
def b2_get_bucket(api):
    if b2 is None:
        raise RuntimeError(
            "b2sdk is not installed. Install 'b2sdk' to use B2 features."
        )
    return api.get_bucket_by_name(config.B2_BUCKET_NAME)


def b2_upload_file(local_file: str, file_name: str):
    api = b2_api()
    logger.debug(f"Uploading {local_file} to B2 as {file_name}")
    uploaded_file = b2_get_bucket(api).upload_local_file(
        local_file=local_file, file_name=file_name
    )
    download_url = api.get_download_url_for_fileid(uploaded_file.id_)
    logger.debug(
        f"Uploaded {local_file} to B2 successfully and got download URL {download_url}"
    )
    return download_url
