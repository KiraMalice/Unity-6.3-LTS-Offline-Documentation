---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.LoadAllAssetsAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.LoadAllAssetsAsync.html"
source_sha256: 2a197dbf7c2fa815a6654082003554170d436be7ef11ee72d4645d14298ef494
---

# [AssetBundle](AssetBundle.md).LoadAllAssetsAsync

## Declaration

```csharp
public AssetBundleRequest LoadAllAssetsAsync();
```

## Declaration

```csharp
public AssetBundleRequest LoadAllAssetsAsync(Type type);
```

## Declaration

```csharp
public AssetBundleRequest LoadAllAssetsAsync();
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | When specified only main or visible objects that derive from the provided type are returned. |

### Description

Loads all Assets contained in the AssetBundle asynchronously.

Additional resources: [AssetBundleRequest.allAssets](AssetBundleRequest-allAssets.md).
