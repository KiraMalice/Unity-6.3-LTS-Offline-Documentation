---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.LoadAssetWithSubAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.LoadAssetWithSubAssets.html"
source_sha256: 9b194d79419c0ad1cb265881d4792df88ec9c17751489074ab60b7dffc43f821
---

# [AssetBundle](AssetBundle.md).LoadAssetWithSubAssets

## Declaration

```csharp
public Object[] LoadAssetWithSubAssets(string name);
```

## Declaration

```csharp
public Object[] LoadAssetWithSubAssets(string name,
Type type);
```

## Declaration

```csharp
public T[] LoadAssetWithSubAssets(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the Asset. |
| type | Type to load. |

### Description

Loads Asset and sub Assets from the AssetBundle synchronously.

Load objects from the Asset and its SubAssets. If the signatures that specify the type are called then the requested type is matched against the Main object and Visible objects in each Asset.
Otherwise the main objects of each Asset is returned. An example usage is to load all sprites from an sprite that uses "Multiple" for its [Sprite Mode](../Manual/texture-type-sprite.md).
