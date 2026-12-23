---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadback.RequestIntoNativeSliceAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadback.RequestIntoNativeSliceAsync.html"
source_sha256: 77b95fe11baa13b5e59a9ded3a45aac9dfb7a702ea6321eba4f9e7b8a83fd0d3
---

# [AsyncGPUReadback](Rendering.AsyncGPUReadback.md).RequestIntoNativeSliceAsync

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestIntoNativeSliceAsync(ref NativeSlice<T> output,
Texture src,
int mipIndex);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestIntoNativeSliceAsync(ref NativeSlice<T> output,
Texture src,
int mipIndex,
TextureFormat dstFormat);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestIntoNativeSliceAsync(ref NativeSlice<T> output,
Texture src,
int mipIndex,
Experimental.Rendering.GraphicsFormat dstFormat);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestIntoNativeSliceAsync(ref NativeSlice<T> output,
Texture src,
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
public static Awaitable<AsyncGPUReadbackRequest> RequestIntoNativeSliceAsync(ref NativeSlice<T> output,
Texture src,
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
| output | Reference to the NativeSlice to write the data into. The underlying memory cannot be Disposed until the request is complete. |
| src | The [Texture](Texture.md) resource to read the data from. |
| mipIndex | The index of the mipmap to fetch. |
| dstFormat | The target [TextureFormat](TextureFormat.md) of the data. Conversion happens automatically if this format is different from the format stored on the GPU. |
| x | The starting x-coordinate, in pixels, of the Texture data to fetch. |
| width | The width, in pixels, of the Texture data to fetch. |
| y | The starting y-coordinate, in pixels, of the Texture data to fetch. |
| height | The height, in pixels, of the Texture data to fetch. |
| z | The starting z-coordinate, in pixels, of the [Texture3D](Texture3D.md) to fetch. For TextureCube, [Texture2DArray](Texture2DArray.md), and TextureCubeArray, this is the index of the start layer. |
| depth | The depth, in pixels of the [Texture3D](Texture3D.md) to fetch. For TextureCube, [Texture2DArray](Texture2DArray.md), and TextureCubeArray, this is the number of layers to retrieve. |

### Description

Retrieves data asynchronously from a GPU Texture resource.

See [AsyncGPUReadback.RequestIntoNativeSlice](Rendering.AsyncGPUReadback.RequestIntoNativeSlice.md).

---

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestIntoNativeSliceAsync(ref NativeSlice<T> output,
ComputeBuffer src);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestIntoNativeSliceAsync(ref NativeSlice<T> output,
ComputeBuffer src,
int size,
int offset);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestIntoNativeSliceAsync(ref NativeSlice<T> output,
GraphicsBuffer src);
```

## Declaration

```csharp
public static Awaitable<AsyncGPUReadbackRequest> RequestIntoNativeSliceAsync(ref NativeSlice<T> output,
GraphicsBuffer src,
int size,
int offset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | Reference to the NativeSlice to write the data into. The underlying memory cannot be Disposed until the request is complete. |
| src | The [GraphicsBuffer](GraphicsBuffer.md) to read the data from. |
| size | The size, in bytes, of the data to retrieve from the [GraphicsBuffer](GraphicsBuffer.md). |
| offset | Offset in bytes in the [GraphicsBuffer](GraphicsBuffer.md). |

### Description

Retrieves data asynchronously from a GPU Graphics Buffer resource.

See [AsyncGPUReadback.RequestIntoNativeSlice](Rendering.AsyncGPUReadback.RequestIntoNativeSlice.md).
