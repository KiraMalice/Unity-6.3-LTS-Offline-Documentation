---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferMode.html"
source_sha256: d7239465c38d71b15dd09a839a16d579645fc95dfe6df3429dcc2e218e2b1b82
---

# ComputeBufferMode

enumeration

## Declaration

```csharp

```

### Description

Intended usage of the buffer.

Use this enum to convey the intended usage of the buffer to the engine, so that Unity can decide where and how to store the buffer contents.

### Properties

| Property | Description |
| --- | --- |
| [Immutable](ComputeBufferMode.Immutable.md) | Static buffer, only initial upload allowed by the CPU |
| [Dynamic](ComputeBufferMode.Dynamic.md) | Dynamic buffer. |
| [SubUpdates](ComputeBufferMode.SubUpdates.md) | Dynamic, unsynchronized access to the buffer. |
