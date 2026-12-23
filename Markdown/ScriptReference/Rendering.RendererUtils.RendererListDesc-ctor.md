---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RendererUtils.RendererListDesc-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RendererUtils.RendererListDesc-ctor.html"
source_sha256: ff987fe79a7a449e4dbc9b39485d2039756a7e8a4162e8d5f621f11476e2f78c
---

# RendererListDesc Constructor

## Declaration

```csharp
public RendererListDesc(Rendering.ShaderTagId passName,
Rendering.CullingResults cullingResult,
Camera camera);
```

## Declaration

```csharp
public RendererListDesc(ShaderTagId[] passNames,
Rendering.CullingResults cullingResult,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| passName | The pass name to use for the RendererList. |
| cullingResult | The culling result used to create the RendererList. |
| camera | The camera Unity uses to determine the current view and sorting properties. |
| passNames | The list of passes to use for the RendererList. |

### Description

Initializes and returns an instance of RendererListDesc.
