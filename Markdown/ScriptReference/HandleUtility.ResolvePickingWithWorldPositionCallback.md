---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.ResolvePickingWithWorldPositionCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.ResolvePickingWithWorldPositionCallback.html"
source_sha256: 2bee77d2a52777d1c351182fe40c2d861db92bad21ad8d28a6b4ee26bc7a1cc6
---

# [HandleUtility](HandleUtility.md).ResolvePickingWithWorldPositionCallback

## Declaration

```csharp
public delegate Object ResolvePickingWithWorldPositionCallback(int localPickingIndex,
Vector3 worldPos,
float depth);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPickingIndex | The 0-based index that specifies what picking index was selected. |
| worldPos | The world space position where the picking occurred. |
| depth | The raw depth value read from the picking render texture. |

### Description

The delegate type to return from [RenderPickingCallback](HandleUtility.RenderPickingCallback.md) through the [RenderPickingResult.resolverWithWorldPos](RenderPickingResult-resolverWithWorldPos.md) member, with the additional world space position and depth information of where the click occurred.

Additional resources: [RenderPickingResult](RenderPickingResult.md).
