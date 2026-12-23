---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderData.ResourceBindingInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderData.ResourceBindingInfo.html"
source_sha256: d65f5839c8169d9642a5fce94177a43eb294eda8e0694f839cb1d8b945948f65
---

# ResourceBindingInfo

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Provides resource layout information about a shader resource binding.

### Properties

| Property | Description |
| --- | --- |
| [Index](ShaderData.ResourceBindingInfo.Index.md) | The index of the shader resource binding (Read Only). The exact value and meaning of this property is platform and graphics API specific. |
| [Kind](ShaderData.ResourceBindingInfo.Kind.md) | The kind of shader resource of this shader resource binding. (Read Only) |
| [Name](ShaderData.ResourceBindingInfo.Name.md) | The name of the shader resource binding (Read Only). |
| [SamplerIndex](ShaderData.ResourceBindingInfo.SamplerIndex.md) | The index of the sampler for this shader resource binding if it's a texture (Read Only). The exact value and meaning of this property is platform and graphics API specific. |
| [Writable](ShaderData.ResourceBindingInfo.Writable.md) | True if the shader resource binding is a read-write resource, such as RWBuffer or RWTexture. (Read Only) |
