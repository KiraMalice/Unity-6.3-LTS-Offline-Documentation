---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadback.RequestAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadback.RequestAsync.html"
source_sha256: 66825afc707bf2b44cb3df24b3f28cbfef9f07283953b1c39fa586e711a00e8a
---

# [AsyncGPUReadback](Rendering.AsyncGPUReadback.md).RequestAsync

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(ComputeBuffer src);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(ComputeBuffer src,
int size,
int offset);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(GraphicsBuffer src);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(GraphicsBuffer src,
int size,
int offset);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(Texture src,
int mipIndex);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(Texture src,
int mipIndex,
TextureFormat dstFormat);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(Texture src,
int mipIndex,
Experimental.Rendering.GraphicsFormat dstFormat);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(Texture src,
int mipIndex,
int x,
int width,
int y,
int height,
int z,
int depth);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(Texture src,
int mipIndex,
int x,
int width,
int y,
int height,
int z,
int depth,
TextureFormat dstFormat);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestAsync(Texture src,
int mipIndex,
int x,
int width,
int y,
int height,
int z,
int depth,
Experimental.Rendering.GraphicsFormat dstFormat);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | Resource to read the data from. |
| size | Size in bytes of the data to be retrieved from the [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md). |
| offset | Offset in bytes in the [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md). |
| mipIndex | Index of the mipmap to be fetched. |
| dstFormat | Target [TextureFormat](TextureFormat.md) of the data. If the target format is different from the format stored on the GPU, the conversion is automatic. |
| x | Starting X coordinate in pixels of the Texture data to be fetched. |
| width | Width in pixels of the Texture data to be fetched. |
| y | Starting Y coordinate in pixels of the Texture data to be fetched. |
| height | Height in pixels of the Texture data to be fetched. |
| z | Depth in pixels for [Texture3D](Texture3D.md) being fetched. Number of layers for TextureCube, TextureArray and TextureCubeArray. |
| depth | Depth in pixels for [Texture3D](Texture3D.md) being fetched. Number of layers for TextureCube, TextureArray and TextureCubeArray. |

### Description

Retrieves data asynchronously from a GPU resource.

See [AsyncGPUReadback.Request](Rendering.AsyncGPUReadback.Request.md).
