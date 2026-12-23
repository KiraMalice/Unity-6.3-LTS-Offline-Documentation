---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.MetadataValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.MetadataValue.html"
source_sha256: 9e87029b81bc1938e8f3b66920d2049fc2a78d24f61dcfb851f5f4da1597a3ac
---

# MetadataValue

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Contains a single metadata value for a batch.

A metadata value is a uint32 value tied to a DOTS-instanced property. Unity passes this metadata to the shader.

### Properties

| Property | Description |
| --- | --- |
| [NameID](Rendering.MetadataValue.NameID.md) | The name ID of the property that the metadata value is tied to. To specify a value for a property declared with UNITY\_DOTS\_INSTANCED\_PROP(float4, Example), pass Shader.PropertyToID("Example") here. |
| [Value](Rendering.MetadataValue.Value.md) | Unity passes this uint32 value to the shader for this property. The value is shared between all instances in the batch.Usage example: provide a buffer address for the property. |
