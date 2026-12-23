---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.html"
source_sha256: d92f6bc3079b477bb2a497a4571486e84295970540a2cd6ff6f3175ba490e6e0
---

# ProcessorInstance

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

[ProcessorInstance](Audio.ProcessorInstance.md) is a handle to the common functionality of a scriptable processor.

This could be a [GeneratorInstance](Audio.GeneratorInstance.md) etc., but with limited structural API available.
Use this together with [ControlContext](Audio.ControlContext.md) to query and send commands to the processor.

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Audio.ProcessorInstance.Equals.md) | Checks if this instance equals another. |
| [GetHashCode](Audio.ProcessorInstance.GetHashCode.md) | Retrieves a hash code based on this instance. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Audio.ProcessorInstance-operator_ne.md) | Checks if two instances are not equal. |
| [operator ==](Audio.ProcessorInstance-operator_eq.md) | Checks if two instances are equal. |
