---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.PassIdentifier-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.PassIdentifier-ctor.html"
source_sha256: ed3ac3389e0e2f5c667c9376d7ed83d08e6de3e981b6a628978c5d27457d101f
---

# PassIdentifier Constructor

## Declaration

```csharp
public PassIdentifier(uint subshaderIndex,
uint passIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| subshaderIndex | The index of the SubShader the Pass belongs to. |
| passIndex | The index of the Pass in the SubShader. |

### Description

Constructs a new PassIdentifier with the given `subshaderIndex` and `passIndex`.
