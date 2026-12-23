---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.AvailableData.Element.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.AvailableData.Element.html"
source_sha256: c25bbb23b8b4b2e03a7079631181ac4531d7b70350ff58b6e7fefbdfce681134
---

**Removed**

# Element

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp
Obsolete
```

### Description

A piece of temporary immutable type-erased data that was sent from ProcessorInstance.Pipe.SendData, received on likely another thread.

You can use ProcessorInstance.AvailableData.Element.TryGetData to test and extract a piece of typed data,
if the current element matches it.
