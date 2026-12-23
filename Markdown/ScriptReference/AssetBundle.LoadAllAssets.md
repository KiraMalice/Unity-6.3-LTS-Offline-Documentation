---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.LoadAllAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.LoadAllAssets.html"
source_sha256: 41500524db266d1a1d119a1226d5b359bb2e17edb44e64497bc5eef5c6fc23e8
---

# [AssetBundle](AssetBundle.md).LoadAllAssets

## Declaration

```csharp
public Object[] LoadAllAssets(Type type);
```

## Declaration

```csharp
public Object[] LoadAllAssets();
```

## Declaration

```csharp
public T[] LoadAllAssets();
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | When specified only main or visible objects that derive from the provided type are returned. |

### Description

Loads all Assets contained in the AssetBundle synchronously.
