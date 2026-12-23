---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabAssetType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabAssetType.html"
source_sha256: 6e670ed5b301ea41dd1242804d4ed5bb1e2977dd5a26bb92f0bc4fda0859b803
---

# PrefabAssetType

enumeration

## Declaration

```csharp

```

### Description

Enum indicating the type of Prefab Asset, such as Regular, Model and Variant.

For an object on a Prefab Asset, the asset itself is checked. For an object on a Prefab instance, its corresponding asset is checked.

### Properties

| Property | Description |
| --- | --- |
| [NotAPrefab](PrefabAssetType.NotAPrefab.md) | The object being queried is not part of a Prefab at all. |
| [Regular](PrefabAssetType.Regular.md) | The object being queried is part of a regular Prefab. |
| [Model](PrefabAssetType.Model.md) | The object being queried is part of a Model Prefab. |
| [Variant](PrefabAssetType.Variant.md) | The object being queried is part of a Prefab Variant. |
| [MissingAsset](PrefabAssetType.MissingAsset.md) | The object being queried is part of a Prefab instance, but because the asset is missing the actual type of Prefab can’t be determined. |
