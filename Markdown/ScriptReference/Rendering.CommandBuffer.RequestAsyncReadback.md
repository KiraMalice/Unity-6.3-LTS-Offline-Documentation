---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.RequestAsyncReadback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.RequestAsyncReadback.html"
source_sha256: 771dcdec049fde97111e4b002f8067fe330bd4cae0fb1d127de520f729a7cb2f
---

# [CommandBuffer](Rendering.CommandBuffer.md).RequestAsyncReadback

## Declaration

```csharp
public void RequestAsyncReadback(ComputeBuffer src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadback(GraphicsBuffer src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadback(ComputeBuffer src,
int size,
int offset,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadback(GraphicsBuffer src,
int size,
int offset,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadback(Texture src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadback(Texture src,
int mipIndex,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadback(Texture src,
int mipIndex,
TextureFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadback(Texture src,
int mipIndex,
Experimental.Rendering.GraphicsFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public void RequestAsyncReadback(Texture src,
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
public void RequestAsyncReadback(Texture src,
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
public void RequestAsyncReadback(Texture src,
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
| src | The resource to read the data from. |
| size | Size in bytes of the data to be retrieved from the [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md). |
| offset | Offset in bytes in the [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md). |
| mipIndex | The index of the mipmap to be fetched. |
| dstFormat | The target [TextureFormat](TextureFormat.md) of the data. Conversion will happen automatically if format is different from the format stored on GPU. |
| x | Starting X coordinate in pixels of the Texture data to be fetched. |
| y | Starting Y coordinate in pixels of the Texture data to be fetched. |
| z | Start Z coordinate in pixels for the [Texture3D](Texture3D.md) being fetched. Index of Start layer for TextureCube, [Texture2DArray](Texture2DArray.md) and TextureCubeArray being fetched. |
| depth | Depth in pixels for [Texture3D](Texture3D.md) being fetched. Number of layers for TextureCube, TextureArray and TextureCubeArray. |
| width | Width in pixels of the Texture data to be fetched. |
| height | Height in pixels of the Texture data to be fetched. |
| callback | A delegate System.Action called once the request is fullfilled. The done request is passed as parameter to the System.Action. |

### Description

Adds an asynchonous GPU readback request command to the command buffer.

Additional resources: [AsyncGPUReadback.Request](Rendering.AsyncGPUReadback.Request.md).
