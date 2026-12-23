---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.EditorCameraUtils.GetRenderersHiddenResultBits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.EditorCameraUtils.GetRenderersHiddenResultBits.html"
source_sha256: ec3150a0f5ebb189dac5e90bd977fc1b0809601821122ee41400508b01ab7235
---

# [EditorCameraUtils](Rendering.EditorCameraUtils.md).GetRenderersHiddenResultBits

## Declaration

```csharp
Obsolete 


public static void GetRenderersHiddenResultBits(ReadOnlySpan<int> rendererIDs,
Span<ulong> resultBits);
```

## Declaration

```csharp
public static void GetRenderersHiddenResultBits(ReadOnlySpan<EntityId> rendererIDs,
Span<ulong> resultBits);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rendererIDs | The span of renderer [instance IDs](Object.GetInstanceID.md) to check. |
| resultBits | The span of visibility statuses the method returns. If a bit is set to one, the corresponding renderer in the `rendererIDs` parameter is not visible in the scene view. The length of the span must be `(rendererIDs.Length + 63) / 64`. Otherwise an exception will be thrown. |

### Description

Gets the scene visibility status of renderers.

Refer to [SceneVisibility](../Manual/SceneVisibility.md) for more information about scene visibility.
