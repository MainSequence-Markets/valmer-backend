from __future__ import annotations

from typing import ClassVar

from msm.base import MarketsMetaTableMixin, MarketsTimeIndexMetaTableMixin

VALMER_MARKETS_NAMESPACE = "valmer_connectors"
VALMER_MARKETS_STORAGE_APP = "valmer_connectors"

# The roles every workload of this repository's branch holds (MetaTables ADR 0029): the migration
# Job declares them after each finalization, so the Jobs and both APIs, recreated or renamed ones
# included, have `editor` on the namespace their branch owns without anybody granting it.
BRANCH_ACCESS = {VALMER_MARKETS_NAMESPACE: "editor"}


class ValmerMarketsMetaTableMixin(MarketsMetaTableMixin):
    __abstract__ = True
    __metatable_namespace__: ClassVar[str] = VALMER_MARKETS_NAMESPACE
    __markets_storage_app__: ClassVar[str] = VALMER_MARKETS_STORAGE_APP


class ValmerMarketsTimeIndexMetaTableMixin(MarketsTimeIndexMetaTableMixin):
    __abstract__ = True
    __metatable_namespace__: ClassVar[str] = VALMER_MARKETS_NAMESPACE
    __markets_storage_app__: ClassVar[str] = VALMER_MARKETS_STORAGE_APP


__all__ = [
    "BRANCH_ACCESS",
    "VALMER_MARKETS_NAMESPACE",
    "VALMER_MARKETS_STORAGE_APP",
    "ValmerMarketsMetaTableMixin",
    "ValmerMarketsTimeIndexMetaTableMixin",
]
