"""Verify the installed wheel using temporary paths only."""
from importlib.metadata import version
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import milvus


assert version("milvus") == "2.1.0"
with TemporaryDirectory() as folder, patch.object(milvus.platform, "system", return_value="test"):
    for name in ("CONFIG_PATH", "LIB_PATH", "LOG_PATH", "EG_PATH"):
        setattr(milvus, name, str(Path(folder, name)) + os.sep)
    milvus.init()
    config = Path(milvus.CONFIG_PATH, milvus.CONFIG_NAME)
    assert config.stat().st_size
    assert Path(milvus.LIB_PATH, "install_deps.sh").is_file()
    assert Path(milvus.EG_PATH, "hello_milvus.py").is_file()
    config.write_text("custom: true")
    milvus.init()
    assert config.read_text() == "custom: true"
