---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadback.RequestIntoNativeSlice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadback.RequestIntoNativeSlice.html"
source_sha256: 7e45d3dd6d003f2f9d2b5851d923ce30dee3716756f18a6e7990c052cc9f65d2
---

# [AsyncGPUReadback](Rendering.AsyncGPUReadback.md).RequestIntoNativeSlice

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest RequestIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
int mipIndex,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest RequestIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
int mipIndex,
TextureFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest RequestIntoNativeSlice(ref NativeSlice<T> output,
Texture src,
int mipIndex,
Experimental.Rendering.GraphicsFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest RequestIntoNativeSlice(ref NativeSlice<T> output,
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
public static Rendering.AsyncGPUReadbackRequest RequestIntoNativeSlice(ref NativeSlice<T> output,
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
| callback | An optional delegate System.Action to call after Unity completes the request. When Unity calls the delegate, it passes the completed request as a parameter to the System.Action. |

### Returns

**AsyncGPUReadbackRequest**
Returns an [AsyncGPUReadbackRequest](Rendering.AsyncGPUReadbackRequest.md) that you can use to determine when the data is available. Otherwise, returns a request with an error.

### Description

Retrieves data asynchronously from a GPU Texture resource.

If the return value is a request with an error, calling [AsyncGPUReadbackRequest.hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) returns true.  
  
For texture data, the extents are checked against the size of the source texture. If graphics [QualitySettings](QualitySettings.md) are set low enough to generate reduced size textures, then the reduced size must be requested. Use QualitySettings.masterTextureLimit to adjust the width and height (and x,y if required), by bit shifting right.  
  
For texture data, use the [SystemInfo.IsFormatSupported](SystemInfo.IsFormatSupported.md) method with the [GraphicsFormatUsage.ReadPixels](Experimental.Rendering.GraphicsFormatUsage.ReadPixels.md) flag to query if the format is supported.  
  
When requesting into multiple slices in the same frame, ensure that each slice comes from a different memory allocation. Using multiple slices from the same allocation within a single frame is not supported.

---

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest RequestIntoNativeSlice(ref NativeSlice<T> output,
ComputeBuffer src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest RequestIntoNativeSlice(ref NativeSlice<T> output,
ComputeBuffer src,
int size,
int offset,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest RequestIntoNativeSlice(ref NativeSlice<T> output,
GraphicsBuffer src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest RequestIntoNativeSlice(ref NativeSlice<T> output,
GraphicsBuffer src,
int size,
int offset,
Action<AsyncGPUReadbackRequest> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | Reference to the NativeSlice to write the data into. The underlying memory cannot be Disposed until the request is complete. |
| src | The [GraphicsBuffer](GraphicsBuffer.md) to read the data from. |
| size | The size, in bytes, of the data to retrieve from the [GraphicsBuffer](GraphicsBuffer.md). |
| offset | Offset in bytes in the [GraphicsBuffer](GraphicsBuffer.md). |
| callback | An optional delegate System.Action to call after Unity completes the request. When Unity calls the delegate, it passes the completed request as a parameter to the System.Action. |

### Returns

**AsyncGPUReadbackRequest**
Returns an [AsyncGPUReadbackRequest](Rendering.AsyncGPUReadbackRequest.md) that you can use to determine when the data is available. Otherwise, returns a request with an error.

### Description

Retrieves data asynchronously from a GPU Graphics Buffer resource.

If the return value is a request with an error, calling [AsyncGPUReadbackRequest.hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) returns true.  
  
For texture data, the extents are checked against the size of the source texture. If graphics [QualitySettings](QualitySettings.md) are set low enough to generate reduced size textures, then the reduced size must be requested. Use QualitySettings.masterTextureLimit to adjust the width and height (and x,y if required), by bit shifting right.  
  
For texture data, use the [SystemInfo.IsFormatSupported](SystemInfo.IsFormatSupported.md) method with the [GraphicsFormatUsage.ReadPixels](Experimental.Rendering.GraphicsFormatUsage.ReadPixels.md) flag to query if the format is supported.
