---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowDrawingSettings-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowDrawingSettings-ctor.html"
source_sha256: 8c2beb0b0c58759154f40221819ab572f75e65dbeabe42eb352c6034ae927a7e
---

# ShadowDrawingSettings Constructor

## Declaration

```csharp
Obsolete 


public ShadowDrawingSettings(Rendering.CullingResults cullingResults,
int lightIndex,
Rendering.BatchCullingProjectionType projectionType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cullResults | The cull results for this light. |
| lightIndex | The light index. |
| projectionType | The projection type of the shadow map. For directional lights this is usually [BatchCullingProjectionType.Orthographic](Rendering.BatchCullingProjectionType.Orthographic.md) and for point or spot lights, it is usually [BatchCullingProjectionType.Perspective](Rendering.BatchCullingProjectionType.Perspective.md). |

### Description

Create a shadow settings object.

Additional resources: [CullingResults](Rendering.CullingResults.md).
