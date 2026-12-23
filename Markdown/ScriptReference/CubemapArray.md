---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CubemapArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CubemapArray.html"
source_sha256: 377a0b12a52b18e132c25eaf0a7dcccd7f0337ba399be908c4630080dc3a805f
---

# CubemapArray

class in
UnityEngine

/

Inherits from:[Texture](Texture.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-CubemapArray.md "Go to CubemapArray Component in the Manual")

## Declaration

```csharp

```

### Description

Class for handling Cubemap arrays.

Modern graphics APIs (e.g. D3D10.1 and later, OpenGL 4.0 and later, Metal on macOS, PS4) support "cubemap arrays",
which are arrays of same size & format cubemaps. From the shader side, they are treated as a single resource, and sampling
them needs an extra coordinate that indicates which array element to sample from.  
  
Typically cubemap arrays are useful for implementing efficient reflection probe, lighting and shadowing systems
(all reflection/cookie/shadow cubemaps in a single array).  
  
Cubemap arrays do not have an import pipeline for them, and must be created from code, either at runtime or in editor
scripts. Using [Graphics.CopyTexture](Graphics.CopyTexture.md) is useful for fast copying of pixel data from regular [Cubemap](Cubemap.md) textures into
elements of a cubemap array. From editor scripts, a common way of creating serialized cubemap array is to create it,
fill with data (either via [Graphics.CopyTexture](Graphics.CopyTexture.md) from regular cubemaps, or via [SetPixels](CubemapArray.SetPixels.md) or
[SetPixels32](CubemapArray.SetPixels32.md)) and save it as an asset via [AssetDatabase.CreateAsset](AssetDatabase.CreateAsset.md).  
  
Note that not all platforms and GPUs support cubemap arrays. Use [SystemInfo.supportsCubemapArrayTextures](SystemInfo-supportsCubemapArrayTextures.md) to check. Also, this class does not support CubemapArray creation with a Crunch compression [TextureFormat](TextureFormat.md).

### Properties

| Property | Description |
| --- | --- |
| [cubemapCount](CubemapArray-cubemapCount.md) | Number of cubemaps in the array (Read Only). |
| [format](CubemapArray-format.md) | Texture format (Read Only). |

### Constructors

| Constructor | Description |
| --- | --- |
| [CubemapArray](CubemapArray-ctor.md) | Create a new cubemap array. |

### Public Methods

| Method | Description |
| --- | --- |
| [Apply](CubemapArray.Apply.md) | Copies changes you've made in a CPU texture to the GPU. |
| [CopyPixels](CubemapArray.CopyPixels.md) | Copies pixel data from another texture on the CPU. |
| [GetPixelData](CubemapArray.GetPixelData.md) | Gets the raw data from a texture. |
| [GetPixels](CubemapArray.GetPixels.md) | Gets the pixel color data for a mipmap level of a face of a slice as Color structs. |
| [GetPixels32](CubemapArray.GetPixels32.md) | Gets the pixel color data for a mipmap level of a face of a slice as Color32 structs. |
| [SetPixelData](CubemapArray.SetPixelData.md) | Sets the raw data of an entire mipmap level of a face directly in CPU memory. |
| [SetPixels](CubemapArray.SetPixels.md) | Sets the pixel colors of an entire mipmap level of a face of a slice. |
| [SetPixels32](CubemapArray.SetPixels32.md) | Sets the pixel colors of an entire mipmap level of a face of a slice. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [allowThreadedTextureCreation](Texture-allowThreadedTextureCreation.md) | Allow Unity internals to perform Texture creation on any thread (rather than the dedicated render thread). |
| [currentTextureMemory](Texture-currentTextureMemory.md) | The amount of memory that all Textures in the scene use. |
| [desiredTextureMemory](Texture-desiredTextureMemory.md) | The total amount of texture memory, in bytes, that Unity would use if no constraints are applied. |
| [GenerateAllMips](Texture.GenerateAllMips.md) | Can be used with Texture constructors that take a mip count to indicate that all mips should be generated. The value of this field is -1. |
| [nonStreamingTextureCount](Texture-nonStreamingTextureCount.md) | The number of non-streaming Textures in the scene. This includes instances of Texture2D and CubeMap Textures. This does not include any other Texture types, or 2D and CubeMap Textures that Unity creates internally. |
| [nonStreamingTextureMemory](Texture-nonStreamingTextureMemory.md) | The amount of memory Unity allocates for non-streaming Textures in the scene. This only includes instances of Texture2D and CubeMap Textures. This does not include any other Texture types, or 2D and CubeMap Textures that Unity creates internally. |
| [streamingMipmapUploadCount](Texture-streamingMipmapUploadCount.md) | How many times has a Texture been uploaded due to Texture mipmap streaming. |
| [streamingRendererCount](Texture-streamingRendererCount.md) | Number of renderers registered with the Texture streaming system. |
| [streamingTextureCount](Texture-streamingTextureCount.md) | Number of streaming Textures. |
| [streamingTextureDiscardUnusedMips](Texture-streamingTextureDiscardUnusedMips.md) | This property forces the streaming Texture system to discard all unused mipmaps instead of caching them until the Texture memory budget is exceeded. This is useful when you profile or write tests to keep a predictable set of Textures in memory. |
| [streamingTextureForceLoadAll](Texture-streamingTextureForceLoadAll.md) | Force streaming Textures to load all mipmap levels. |
| [streamingTextureLoadingCount](Texture-streamingTextureLoadingCount.md) | Number of streaming Textures with mipmaps currently loading. |
| [streamingTexturePendingLoadCount](Texture-streamingTexturePendingLoadCount.md) | Number of streaming Textures with outstanding mipmaps to be loaded. |
| [targetTextureMemory](Texture-targetTextureMemory.md) | Total texture memory usage in bytes after applying the memory budget and loading all textures. |
| [totalTextureMemory](Texture-totalTextureMemory.md) | The total texture memory, in bytes, that Unity would use if all textures are loaded at full resolution. |

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |
| [anisoLevel](Texture-anisoLevel.md) | Defines the anisotropic filtering level of the Texture. |
| [dimension](Texture-dimension.md) | Dimensionality (type) of the Texture. |
| [filterMode](Texture-filterMode.md) | Filtering mode of the Texture. |
| [graphicsFormat](Texture-graphicsFormat.md) | Returns the GraphicsFormat format or color format of a Texture object. |
| [graphicsTexture](Texture-graphicsTexture.md) | GraphicsTexture that represents the texture resource uploaded to the graphics device. |
| [height](Texture-height.md) | Height of the Texture in pixels. |
| [imageContentsHash](Texture-imageContentsHash.md) | The hash value of the Texture. |
| [isDataSRGB](Texture-isDataSRGB.md) | Returns true if the texture pixel data is in sRGB color space. |
| [isReadable](Texture-isReadable.md) | Whether Unity stores an additional copy of this texture's pixel data in CPU-addressable memory. |
| [mipMapBias](Texture-mipMapBias.md) | The mipmap bias of the Texture. |
| [mipmapCount](Texture-mipmapCount.md) | How many mipmap levels are in this Texture. |
| [updateCount](Texture-updateCount.md) | This counter is incremented when the Texture is updated. |
| [width](Texture-width.md) | Width of the Texture in pixels. |
| [wrapMode](Texture-wrapMode.md) | Options for sampling a texture if a texture coordinate is outside the [0, 1] range. |
| [wrapModeU](Texture-wrapModeU.md) | Options for sampling a texture if the U texture coordinate is outside the [0, 1] range. |
| [wrapModeV](Texture-wrapModeV.md) | Options for sampling a texture if the V texture coordinate is outside the [0, 1] range. |
| [wrapModeW](Texture-wrapModeW.md) | Options for sampling a texture if the W coordinate is outside the [0, 1] range. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |
| [GetNativeTexturePtr](Texture.GetNativeTexturePtr.md) | Retrieve a native (underlying graphics API) pointer to the Texture resource. |
| [IncrementUpdateCount](Texture.IncrementUpdateCount.md) | Increment the update counter. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |
| [SetGlobalAnisotropicFilteringLimits](Texture.SetGlobalAnisotropicFilteringLimits.md) | Sets Anisotropic limits. |
| [SetStreamingTextureMaterialDebugProperties](Texture.SetStreamingTextureMaterialDebugProperties.md) | This function sets mipmap streaming debug properties on all materials known by the mipmap streaming system. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
