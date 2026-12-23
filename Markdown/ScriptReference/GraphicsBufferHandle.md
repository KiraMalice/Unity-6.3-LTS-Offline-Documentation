---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBufferHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBufferHandle.html"
source_sha256: 5b5c7bc25ba121e33eeab78bb8b72cb72e91d4857a539152ad422e8802a3cdc3
---

# GraphicsBufferHandle

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Stores the internal handle of a [GraphicsBuffer](GraphicsBuffer.md) using a plain integer value.

The purpose of `GraphicsBufferHandle` is to represent a [GraphicsBuffer](GraphicsBuffer.md) using a struct which can be stored in unmanaged memory. This is necessary to interact with certain Unity APIs that may involve `unsafe`, Burst compatible code, and/or unmanaged memory such as NativeArray. For example, some parts of the [BatchRendererGroup](Rendering.BatchRendererGroup.md) API use `GraphicsBufferHandle` to be able to set buffers from Burst compatible code.  
  
Any `GraphicsBufferHandle` instances with the same `value` are completely equivalent to one another. A `GraphicsBufferHandle` can be manually constructed with any `uint` value that originates from a valid `GraphicsBufferHandle.value`. For example, you could store the `value` into a `NativeArray<uint>`, and later construct a new `GraphicsBufferHandle` with the same integer read from the array, and it would be equivalent to the original `GraphicsBufferHandle`.  
  
A `GraphicsBufferHandle` is valid as long as the [GraphicsBuffer](GraphicsBuffer.md) it has been fetched from has not been disposed.

### Properties

| Property | Description |
| --- | --- |
| [value](GraphicsBufferHandle-value.md) | The integer value of this GraphicsBufferHandle. |

### Public Methods

| Method | Description |
| --- | --- |
| [CompareTo](GraphicsBufferHandle.CompareTo.md) | Compares this GraphicsBufferHandle with another to determine their relative positions in the sort order, according to their integer values. |
| [Equals](GraphicsBufferHandle.Equals.md) | Checks if this GraphicsBufferHandle and another are equal, based on their integer values. |
