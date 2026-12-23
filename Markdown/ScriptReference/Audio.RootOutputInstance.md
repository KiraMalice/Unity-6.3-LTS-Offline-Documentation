---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RootOutputInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RootOutputInstance.html"
source_sha256: c3560440c9beb8a82b170a0a3a712868972252ea8295fbd2e27ade02e6f0d318
---

# RootOutputInstance

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

A [ProcessorInstance](Audio.ProcessorInstance.md) with extra callbacks intended to allow scheduling different management and compute work
over the course of a mix frame. Finally, additional audio can be appended to the final audio output.

Usage of this is generally very low level, and intended to provide integration points for internal or external audio middleware,
that share the same input/output resources as the host audio system.
Create instances of these using [ControlContext.AllocateRootOutput](Audio.ControlContext.AllocateRootOutput.md).

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Audio.RootOutputInstance.Equals.md) | Checks if this instance equals another. |
| [GetHashCode](Audio.RootOutputInstance.GetHashCode.md) | Retrieves a hash code based on this instance. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Audio.RootOutputInstance-operator_ne.md) | Checks if two instances are not equal. |
| [operator ==](Audio.RootOutputInstance-operator_eq.md) | Checks if two instances are equal. |
| [ProcessorInstance](Audio.RootOutputInstance-operator_RootOutputInstance.md) | Convert this RootOutputInstance to its more general ProcessorInstance representation. |
