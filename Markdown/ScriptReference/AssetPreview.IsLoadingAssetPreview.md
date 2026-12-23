---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPreview.IsLoadingAssetPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPreview.IsLoadingAssetPreview.html"
source_sha256: 2894ab19223357b276565ae34f8be1e4139cf5c506773ffee87384dc117e95c6
---

# [AssetPreview](AssetPreview.md).IsLoadingAssetPreview

## Declaration

```csharp
public static bool IsLoadingAssetPreview(EntityId entityId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| entityId | EntityId of the asset a preview was requested for by [AssetPreview.GetAssetPreview](AssetPreview.GetAssetPreview.md). Obtain it by calling [Object.GetEntityId](Object.GetEntityId.md) on the same Object you passed to AssetPreview.GetAssetPreview(Object). |

### Returns

**bool**
True if the preview for the asset is still loading. Returns false once it has finished loading, or if no preview was requested for the asset.

### Description

Checks whether the preview for a specific asset is still loading. Previews load asynchronously, so poll this and repaint when it finishes.

---

## Declaration

```csharp
public static bool IsLoadingAssetPreview(int instanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceID | InstanceID of the asset that a preview was requested for by [AssetPreview.GetAssetPreview](AssetPreview.GetAssetPreview.md). |

### Returns

**bool**
True if the preview for the asset is still loading. Returns false once it has finished loading, or if no preview was requested for the asset.

### Description

Checks whether the preview for a specific asset is still loading, using the asset's instance ID. Prefer AssetPreview.IsLoadingAssetPreview(EntityId).
