---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer.CopyCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer.CopyCount.html"
source_sha256: db18714eb3048abe5df2e66008f4ec31ad749eca077b4bb5763ada0ed6799f6c
---

# [ComputeBuffer](ComputeBuffer.md).CopyCount

## Declaration

```csharp
public static void CopyCount(ComputeBuffer src,
ComputeBuffer dst,
int dstOffsetBytes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | Append/consume buffer to copy the counter from. |
| dst | A buffer to copy the counter to. |
| dstOffsetBytes | Target byte offset in `dst`. |

### Description

Copy counter value of append/consume buffer into another buffer.

Append/consume and counter buffers (see [ComputeBufferType.Append](ComputeBufferType.Append.md), [ComputeBufferType.Counter](ComputeBufferType.Counter.md)) keep track of the number of elements in them with a special counter variable. CopyCount takes a buffer as `src`, and copies its counter
value into `dst` buffer at given byte offset.  
  
This is most commonly used in conjunction with [Graphics.DrawProceduralIndirect](Graphics.DrawProceduralIndirect.md),
to render arbitrary number of primitives without reading their count back to the CPU.  
  
On DX11 there is a restriction on the `dst` buffer - it must have been created with [ComputeBufferType.Raw](ComputeBufferType.Raw.md) or [ComputeBufferType.IndirectArguments](ComputeBufferType.IndirectArguments.md) type. On other platforms `dst` can be any type.  
  
Additional resources: [SetCounterValue](ComputeBuffer.SetCounterValue.md).
