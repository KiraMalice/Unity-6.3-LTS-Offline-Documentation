---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.DispatchCompute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.DispatchCompute.html"
source_sha256: faadd330e9d85baf8c45cfbb4b7f0c01805dff2dbbf5727db413b1180b12751d
---

# [CommandBuffer](Rendering.CommandBuffer.md).DispatchCompute

## Declaration

```csharp
public void DispatchCompute(ComputeShader computeShader,
int kernelIndex,
int threadGroupsX,
int threadGroupsY,
int threadGroupsZ);
```

## Declaration

```csharp
public void DispatchCompute(ComputeShader computeShader,
int kernelIndex,
ComputeBuffer indirectBuffer,
uint argsOffset);
```

## Declaration

```csharp
public void DispatchCompute(ComputeShader computeShader,
int kernelIndex,
GraphicsBuffer indirectBuffer,
uint argsOffset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeShader | [ComputeShader](ComputeShader.md) to execute. |
| kernelIndex | Kernel index to execute, see [ComputeShader.FindKernel](ComputeShader.FindKernel.md). |
| threadGroupsX | Number of work groups in the X dimension. |
| threadGroupsY | Number of work groups in the Y dimension. |
| threadGroupsZ | Number of work groups in the Z dimension. |
| indirectBuffer | [ComputeBuffer](ComputeBuffer.md) with dispatch arguments. |
| argsOffset | Byte offset indicating the location of the dispatch arguments in the buffer. |

### Description

Add a command to execute a [ComputeShader](ComputeShader.md).

When the command buffer executes, a compute shader kernel is dispatched, with work group size either specified directly (see [ComputeShader.Dispatch](ComputeShader.Dispatch.md))
or read from the GPU buffer (see [ComputeShader.DispatchIndirect](ComputeShader.DispatchIndirect.md)).
