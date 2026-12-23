---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AsyncGPUReadback.Request.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AsyncGPUReadback.Request.html"
source_sha256: 93d43319a31349eeccc99cd5c3ecc0a28ac6e3a6d2b0c833f71e14ef564141cd
---

# [AsyncGPUReadback](Rendering.AsyncGPUReadback.md).Request

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest Request(ComputeBuffer src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest Request(GraphicsBuffer src,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest Request(ComputeBuffer src,
int size,
int offset,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest Request(GraphicsBuffer src,
int size,
int offset,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest Request(Texture src,
int mipIndex,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest Request(Texture src,
int mipIndex,
TextureFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest Request(Texture src,
int mipIndex,
Experimental.Rendering.GraphicsFormat dstFormat,
Action<AsyncGPUReadbackRequest> callback);
```

## Declaration

```csharp
public static Rendering.AsyncGPUReadbackRequest Request(Texture src,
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
public static Rendering.AsyncGPUReadbackRequest Request(Texture src,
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
public static Rendering.AsyncGPUReadbackRequest Request(Texture src,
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
| src | Resource to read the data from. |
| size | Size in bytes of the data to be retrieved from the [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md). |
| offset | Offset in bytes in the [ComputeBuffer](ComputeBuffer.md) or [GraphicsBuffer](GraphicsBuffer.md). |
| mipIndex | Index of the mipmap to be fetched. |
| dstFormat | Target [TextureFormat](TextureFormat.md) of the data. If the target format is different from the format stored on the GPU, the conversion is automatic. |
| x | Starting X coordinate in pixels of the Texture data to be fetched. |
| width | Width in pixels of the Texture data to be fetched. |
| y | Starting Y coordinate in pixels of the Texture data to be fetched. |
| height | Height in pixels of the Texture data to be fetched. |
| z | Start Z coordinate in pixels for the [Texture3D](Texture3D.md) being fetched. Index of Start layer for TextureCube, [Texture2DArray](Texture2DArray.md) and TextureCubeArray being fetched. |
| depth | Depth in pixels for [Texture3D](Texture3D.md) being fetched. Number of layers for TextureCube, TextureArray and TextureCubeArray. |
| callback | An optional delegate System.Action called once the request is fullfilled. The completed request is passed as parameter to the System.Action. |

### Returns

**AsyncGPUReadbackRequest**
Returns an [AsyncGPUReadbackRequest](Rendering.AsyncGPUReadbackRequest.md) that you can use to determine when the data is available. Otherwise, a request with an error is returned.

### Description

Retrieves data asynchronously from a GPU resource.

If a request with an error is returned, calling [AsyncGPUReadbackRequest.hasError](Rendering.AsyncGPUReadbackRequest-hasError.md) returns true.  
  
 For texture data, the extents are checked against the size of the source texture. If graphics [QualitySettings](QualitySettings.md) are set low enough to generate reduced size textures, then the reduced size must be requested. Use QualitySettings.masterTextureLimit to adjust the width and height (and x,y if required), by bit shifting right.  
  
 For texture data, use the [SystemInfo.IsFormatSupported](SystemInfo.IsFormatSupported.md) method with the [GraphicsFormatUsage.ReadPixels](Experimental.Rendering.GraphicsFormatUsage.ReadPixels.md) flag to query if the format is supported.  
  
 If you use this function to request data about a temporary render texture, don't release the texture using [RenderTexture.ReleaseTemporary](RenderTexture.ReleaseTemporary.md) until the request is complete.
