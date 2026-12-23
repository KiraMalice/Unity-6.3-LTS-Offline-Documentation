---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.RequestAsyncReadbackIntoNativeSlice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.RequestAsyncReadbackIntoNativeSlice.html"
source_sha256: c458e44a8bb99b07d94d008cc0502a6ae69f7b969be7c280871911fbb70e61a3
---

# [CommandBuffer](Rendering.CommandBuffer.md).RequestAsyncReadbackIntoNativeSlice

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
int mipIndex,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
int mipIndex,
TextureFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
int mipIndex,
Experimental.Rendering.GraphicsFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
int mipIndex,
int x,
int width,
int y,
int height,
int z,
int depth,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
int mipIndex,
int x,
int width,
int y,
int height,
int z,
int depth,
TextureFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
int mipIndex,
int x,
int width,
int y,
int height,
int z,
int depth,
Experimental.Rendering.GraphicsFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | Reference to a NativeSlice to write the data into. |
| src | The resource to read the data from. |
| mipIndex | The index of the mipmap to fetch. |
| dstFormat | The target [TextureFormat](TextureFormat.md) of the data. If the target format is different from the format stored on the GPU, the conversion is automatic. |
| x | The starting x-coordinate, in pixels, of the Texture data to fetch. |
| y | The starting y-coordinate, in pixels, of the Texture data to fetch. |
| z | The starting z-coordinate, in pixels, of the [Texture3D](Texture3D.md) to fetch. For TextureCube, [Texture2DArray](Texture2DArray.md), and TextureCubeArray, this is the index of the start layer. |
| width | The width, in pixels, of the Texture data to fetch. |
| height | The height, in pixels, of the Texture data to fetch. |
| depth | The depth, in pixels of the [Texture3D](Texture3D.md) to fetch. For TextureCube, [Texture2DArray](Texture2DArray.md), and TextureCubeArray, this is the number of layers to retrieve. |
| callback | A delegate System.Action to call after Unity completes the request. When Unity calls the delegate, it passes the completed request as a parameter to the System.Action. |

### Description

Adds an asynchonous GPU readback request command to the command buffer.

Additional resources: [AsyncGPUReadback.RequestIntoNativeSlice](Rendering.AsyncGPUReadback.RequestIntoNativeSlice.md).

---

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
ComputeBuffer src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
ComputeBuffer src,
int size,
int offset,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
GraphicsBuffer src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadbackIntoNativeSlice(ref NativeSlice<T> output,
GraphicsBuffer src,
int size,
int offset,
Action<AsyncGPUReadbackRequest> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | Reference to a NativeSlice to write the data into. |
| src | The resource to read the data from. |
| size | The size, in bytes, of the data to retrieve from the [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md). |
| offset | The offset in bytes in the [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md). |
| callback | A delegate System.Action to call after Unity completes the request. When Unity calls the delegate, it passes the completed request as a parameter to the System.Action. |

### Description

Adds an asynchonous GPU readback request command to the command buffer.

Additional resources: [AsyncGPUReadback.RequestIntoNativeSlice](Rendering.AsyncGPUReadback.RequestIntoNativeSlice.md).
