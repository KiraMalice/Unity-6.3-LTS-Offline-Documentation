---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpriteRenderer.UnregisterSpriteChangeCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpriteRenderer.UnregisterSpriteChangeCallback.html"
source_sha256: cea7a2ff069ad31f56279d2c1638dee49a7ae66fbaf50c2e3d144642d4a10a8e
---

# [SpriteRenderer](SpriteRenderer.md).UnregisterSpriteChangeCallback

## Declaration

```csharp
public void UnregisterSpriteChangeCallback(UnityAction<SpriteRenderer> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The callback to be removed. |

### Description

Removes a callback (that receives a notification when the Sprite reference changes) that was previously registered to a SpriteRenderer.
