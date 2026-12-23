---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.IO.LowLevel.Unsafe.ReadCommandArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.IO.LowLevel.Unsafe.ReadCommandArray.html"
source_sha256: 4999b4e593e4160d4c0b49a25e34539ed4abf51c148985c9cac01b11de0e5f3a
---

# ReadCommandArray

struct in
Unity.IO.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

An array of [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) instances to pass to [AsyncReadManager.Read](Unity.IO.LowLevel.Unsafe.AsyncReadManager.Read.md) and [AsyncReadManager.ReadDeferred](Unity.IO.LowLevel.Unsafe.AsyncReadManager.ReadDeferred.md).

To create a ReadCommandArray object, use [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md) to allocate an array of ReadCommands (or allocate a NativeArray) and populate it with the commands to perform.
You must set [CommandCount](Unity.IO.LowLevel.Unsafe.ReadCommandArray.CommandCount.md) to the number of commands in the array. Failure to do so is dangerous and could lead to buffer overruns or skipping the read commands at the end.

### Properties

| Property | Description |
| --- | --- |
| [CommandCount](Unity.IO.LowLevel.Unsafe.ReadCommandArray.CommandCount.md) | The number of individual entries in the array of ReadCommands pointed to by ReadCommands. |
| [ReadCommands](Unity.IO.LowLevel.Unsafe.ReadCommandArray.ReadCommands.md) | Pointer to a NativeArray of ReadCommands. |
