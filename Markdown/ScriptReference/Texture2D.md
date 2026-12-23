---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.html"
source_sha256: a731b4897ba7d5da8223b1dd004756020760e6e41882f2dcd2715d7c282e75dd
---

# Texture2D

class in
UnityEngine

/

Inherits from:[Texture](Texture.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Class that represents textures in C# code.

Use this class to create textures, or to modify existing [texture assets](../Manual/Textures.md).  
  
The [ImageConversion](ImageConversion.md) class provides extension methods to this class that handle image encoding functionality. For details on those methods, see the [ImageConversion](ImageConversion.md) documentation.  
  
Do not assume that the texture will be created and available in [Awake](MonoBehaviour.Awake.md). All texture uploads are synchronized on the Main thread at [Start](MonoBehaviour.Start.md). Perform texture operations in [Start](MonoBehaviour.Start.md).

### Static Properties

| Property | Description |
| --- | --- |
| [blackTexture](Texture2D-blackTexture.md) | Gets a small Texture with all black pixels. |
| [grayTexture](Texture2D-grayTexture.md) | Gets a small Texture with all gray pixels. |
| [linearGrayTexture](Texture2D-linearGrayTexture.md) | Gets a small Texture with all gray pixels. |
| [normalTexture](Texture2D-normalTexture.md) | Gets a small Texture with pixels that represent surface normal vectors at a neutral position. |
| [redTexture](Texture2D-redTexture.md) | Gets a small Texture with all red pixels. |
| [whiteTexture](Texture2D-whiteTexture.md) | Gets a small Texture with all white pixels. |

### Properties

| Property | Description |
| --- | --- |
| [activeMipmapLimit](Texture2D-activeMipmapLimit.md) | The number of high resolution mipmap levels from the texture that Unity doesn't upload to the GPU. (Read Only) |
| [alphaIsTransparency](Texture2D-alphaIsTransparency.md) | Indicates whether this texture was imported with TextureImporter.alphaIsTransparency enabled. This setting is available only in the Editor scripts. Note that changing this setting will have no effect; it must be enabled in TextureImporter instead. |
| [calculatedMipmapLevel](Texture2D-calculatedMipmapLevel.md) | The mipmap level calculated by the streaming system, which takes into account the streaming Cameras and the location of the objects containing this Texture. This is unaffected by requestedMipmapLevel or minimumMipmapLevel. |
| [desiredMipmapLevel](Texture2D-desiredMipmapLevel.md) | The mipmap level that the streaming system would load before memory budgets are applied. |
| [format](Texture2D-format.md) | The format of the pixel data in the texture (Read Only). |
| [ignoreMipmapLimit](Texture2D-ignoreMipmapLimit.md) | This property causes a texture to ignore all texture mipmap limit settings. |
| [loadedMipmapLevel](Texture2D-loadedMipmapLevel.md) | The mipmap level that is currently loaded by the streaming system. |
| [loadingMipmapLevel](Texture2D-loadingMipmapLevel.md) | The mipmap level that the mipmap streaming system is in the process of loading. |
| [minimumMipmapLevel](Texture2D-minimumMipmapLevel.md) | Restricts the mipmap streaming system to a minimum mip level for this Texture. |
| [mipmapLimitGroup](Texture2D-mipmapLimitGroup.md) | The name of the texture mipmap limit group that this texture is associated with. (Read Only) |
| [requestedMipmapLevel](Texture2D-requestedMipmapLevel.md) | The mipmap level to load. |
| [streamingMipmaps](Texture2D-streamingMipmaps.md) | Determines whether mipmap streaming is enabled for this Texture. |
| [streamingMipmapsPriority](Texture2D-streamingMipmapsPriority.md) | Sets the relative priority for this Texture when reducing memory size to fit within the memory budget. |
| [vtOnly](Texture2D-vtOnly.md) | Returns true if the VTOnly checkbox was checked when the texture was imported; otherwise returns false. For additional information, see TextureImporter.vtOnly. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Texture2D](Texture2D-ctor.md) | Create a new empty texture. |

### Public Methods

| Method | Description |
| --- | --- |
| [Apply](Texture2D.Apply.md) | Copies changes you've made in a CPU texture to the GPU. |
| [ClearMinimumMipmapLevel](Texture2D.ClearMinimumMipmapLevel.md) | Resets the minimumMipmapLevel field. |
| [ClearRequestedMipmapLevel](Texture2D.ClearRequestedMipmapLevel.md) | Resets the requestedMipmapLevel field. |
| [Compress](Texture2D.Compress.md) | Compress texture at runtime to DXT/BCn or ETC formats. |
| [CopyPixels](Texture2D.CopyPixels.md) | Copies pixel data from another texture on the CPU. |
| [GetPixel](Texture2D.GetPixel.md) | Gets the pixel color at coordinates (x, y). |
| [GetPixelBilinear](Texture2D.GetPixelBilinear.md) | Gets the filtered color at the normalized coordinates (u, v). |
| [GetPixelData](Texture2D.GetPixelData.md) | Gets the raw data from a texture. |
| [GetPixels](Texture2D.GetPixels.md) | Gets the pixel color data for a mipmap level as Color structs. |
| [GetPixels32](Texture2D.GetPixels32.md) | Gets the pixel color data for a mipmap level as Color32 structs. |
| [GetRawTextureData](Texture2D.GetRawTextureData.md) | Gets the raw data from a texture, as an array that points to memory. |
| [IsRequestedMipmapLevelLoaded](Texture2D.IsRequestedMipmapLevelLoaded.md) | Checks to see whether the mipmap level set by requestedMipmapLevel has finished loading. |
| [LoadRawTextureData](Texture2D.LoadRawTextureData.md) | Sets the raw data of an entire texture in CPU memory. |
| [PackTextures](Texture2D.PackTextures.md) | Packs multiple Textures into a texture atlas. |
| [ReadPixels](Texture2D.ReadPixels.md) | Reads pixels from the current render target and writes them to a texture. |
| [Reinitialize](Texture2D.Reinitialize.md) | Reinitializes a Texture2D, making it possible for you to replace width, height, textureformat, and graphicsformat data for that texture. |
| [SetPixel](Texture2D.SetPixel.md) | Sets the pixel color at coordinates (x,y). |
| [SetPixelData](Texture2D.SetPixelData.md) | Sets the raw data of an entire mipmap level directly in CPU memory. |
| [SetPixels](Texture2D.SetPixels.md) | Sets the pixel colors of an entire mipmap level. |
| [SetPixels32](Texture2D.SetPixels32.md) | Sets the pixel colors of an entire mipmap level. |
| [UpdateExternalTexture](Texture2D.UpdateExternalTexture.md) | Updates Unity texture to use different native texture object. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateExternalTexture](Texture2D.CreateExternalTexture.md) | Creates a Unity Texture out of an externally created native texture object. |
| [GenerateAtlas](Texture2D.GenerateAtlas.md) | Packs a set of rectangles into a square atlas, with optional padding between rectangles. |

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
