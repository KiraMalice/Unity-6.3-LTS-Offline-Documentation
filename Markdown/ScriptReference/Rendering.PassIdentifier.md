---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.PassIdentifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.PassIdentifier.html"
source_sha256: 821622c933a54456c5924e6b4fc6a45315d6a9a342d36f125ccbf8584a557035
---

# PassIdentifier

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents an identifier of a specific Pass in a Shader.

Additional resources: [Shader](Shader.md), [ShaderUtil](ShaderUtil.md), [Pass](../Manual/SL-Pass.md).

### Properties

| Property | Description |
| --- | --- |
| [PassIndex](Rendering.PassIdentifier.PassIndex.md) | The index of the pass within the subshader (Read Only). |
| [SubshaderIndex](Rendering.PassIdentifier.SubshaderIndex.md) | The index of the subshader within the shader (Read Only). |

### Constructors

| Constructor | Description |
| --- | --- |
| [PassIdentifier](Rendering.PassIdentifier-ctor.md) | Constructs a new PassIdentifier with the given subshaderIndex and passIndex. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Rendering.PassIdentifier-operator_ne.md) | Returns true if the pass identifiers are not the same. Otherwise, returns false. |
| [operator ==](Rendering.PassIdentifier-operator_eq.md) | Returns true if the pass identifiers are the same. Otherwise, returns false. |
