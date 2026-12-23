---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomRenderTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomRenderTexture.html"
source_sha256: db2cba0c30a9a006f61687e4d756d15a32461fa02d7b251ed64290232f2fe1b4
---

# CustomRenderTexture

class in
UnityEngine

/

Inherits from:[RenderTexture](RenderTexture.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-CustomRenderTexture.md "Go to CustomRenderTexture Component in the Manual")

## Declaration

```csharp

```

### Description

Custom Render Textures are an extension to Render Textures that allow you to render directly to the Texture using a Shader.

Custom Render Textures are an extension to Render Textures that allow you to update a texture with a Shader, and then use it in a regular Material. This is useful for implementing all kinds of complex simulations, for instance: water caustics, ripple simulations for rain effects, or splatting liquids against a wall. Also provided is a scripting and Shader framework to help with more complicated configurations like partial or multi-pass updates, and varying update frequency.

### Properties

| Property | Description |
| --- | --- |
| [cubemapFaceMask](CustomRenderTexture-cubemapFaceMask.md) | The bit field that you can use to enable or disable update on each of the cubemap faces. The bit order from least to most significant bit is as follows: +X, -X, +Y, -Y, +Z, -Z. |
| [doubleBuffered](CustomRenderTexture-doubleBuffered.md) | When this parameter is set to true, Unity double-buffers the Custom Render Texture so that you can access it during its own update. |
| [initializationColor](CustomRenderTexture-initializationColor.md) | The color that Unity uses to initialize a Custom Render Texture. Unity ignores this parameter if an initializationMaterial is set. |
| [initializationMaterial](CustomRenderTexture-initializationMaterial.md) | The Material that Unity uses to initialize a Custom Render Texture. Initialization texture and color are ignored if you have set this parameter. |
| [initializationMode](CustomRenderTexture-initializationMode.md) | Determine how Unity initializes a texture. |
| [initializationSource](CustomRenderTexture-initializationSource.md) | Determine if Unity initializes the Custom Render Texture with a Texture and a Color or a Material. |
| [initializationTexture](CustomRenderTexture-initializationTexture.md) | The Texture that Unity uses to initialize a Custom Render Texture, multiplied by the initialization color. Unity ignores this parameter if an initializationMaterial is set. |
| [material](CustomRenderTexture-material.md) | The Material that Unity uses to initialize the content of a Custom Render Texture. |
| [shaderPass](CustomRenderTexture-shaderPass.md) | The Shader Pass Unity uses to update the Custom Render Texture. |
| [updateMode](CustomRenderTexture-updateMode.md) | Determine how Unity updates the Custom Render Texture. |
| [updatePeriod](CustomRenderTexture-updatePeriod.md) | The period in seconds that Unity updates real-time Custom Render Textures. A value of 0.0 means Unity updates real-time Custom Render Textures every frame. |
| [updateZoneSpace](CustomRenderTexture-updateZoneSpace.md) | The space in which Unity expresses update zones. You can set this to Normalized or Pixel space. |
| [wrapUpdateZones](CustomRenderTexture-wrapUpdateZones.md) | When this parameter is set to true, Unity wraps Update zones around the border of the Custom Render Texture. Otherwise, Unity clamps Update zones at the border of the Custom Render Texture. |

### Constructors

| Constructor | Description |
| --- | --- |
| [CustomRenderTexture](CustomRenderTexture-ctor.md) | Create a new Custom Render Texture. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearUpdateZones](CustomRenderTexture.ClearUpdateZones.md) | Clear all Update Zones. |
| [EnsureDoubleBufferConsistency](CustomRenderTexture.EnsureDoubleBufferConsistency.md) | Updates the internal Render Texture that a Custom Render Texture uses for double buffering, so that it matches the size and format of the Custom Render Texture. |
| [GetDoubleBufferRenderTexture](CustomRenderTexture.GetDoubleBufferRenderTexture.md) | Gets the Render Texture that this Custom Render Texture uses for double buffering. |
| [GetUpdateZones](CustomRenderTexture.GetUpdateZones.md) | Returns the list of Update Zones. |
| [Initialize](CustomRenderTexture.Initialize.md) | Initializes the Custom Render Texture at the start of the next frame. Unity calls /Initialise()/ before /CustomRenderTexture.Update/. |
| [SetUpdateZones](CustomRenderTexture.SetUpdateZones.md) | Setup the list of Update Zones for the Custom Render Texture. |
| [Update](CustomRenderTexture.Update.md) | Triggers an update of the Custom Render Texture. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [active](RenderTexture-active.md) | Currently active render texture. |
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
| [antiAliasing](RenderTexture-antiAliasing.md) | The antialiasing level for the RenderTexture. |
| [autoGenerateMips](RenderTexture-autoGenerateMips.md) | Mipmap levels are generated automatically when this flag is set. |
| [bindTextureMS](RenderTexture-bindTextureMS.md) | If true and antiAliasing is greater than 1, the render texture will not be resolved by default. Use this if the render texture needs to be bound as a multisampled texture in a shader. |
| [colorBuffer](RenderTexture-colorBuffer.md) | Color buffer of the render texture (Read Only). |
| [depth](RenderTexture-depth.md) | The precision of the render texture's depth buffer in bits (0, 16, 24 and 32 are supported). |
| [depthBuffer](RenderTexture-depthBuffer.md) | Depth/stencil buffer of the render texture (Read Only). |
| [depthStencilFormat](RenderTexture-depthStencilFormat.md) | The format of the depth/stencil buffer. |
| [descriptor](RenderTexture-descriptor.md) | This struct contains all the information required to create a RenderTexture. It can be copied, cached, and reused to easily create RenderTextures that all share the same properties. |
| [dimension](RenderTexture-dimension.md) | Dimensionality (type) of the render texture. |
| [enableRandomWrite](RenderTexture-enableRandomWrite.md) | Enable random access write into this render texture on Shader Model 5.0 level shaders. |
| [enableShadingRate](RenderTexture-enableShadingRate.md) | Make this render texture usable as a shading rate image. |
| [graphicsFormat](RenderTexture-graphicsFormat.md) | The color format of the render texture. You can set the color format to None to achieve depth-only rendering. |
| [height](RenderTexture-height.md) | The height of the render texture in pixels. |
| [memorylessMode](RenderTexture-memorylessMode.md) | The render texture memoryless mode property. |
| [sRGB](RenderTexture-sRGB.md) | Does this render texture use sRGB read/write conversions? (Read Only). |
| [stencilFormat](RenderTexture-stencilFormat.md) | The format of the stencil data that you can encapsulate within a RenderTexture.Specifying this property creates a stencil element for the RenderTexture and sets its format. This allows for stencil data to be bound as a Texture to all shader types for the platforms that support it. This property does not specify the format of the stencil buffer, which is constrained by the depth buffer format specified in RenderTexture.depth.Currently, most platforms only support R8\_UInt (DirectX11, DirectX12). |
| [useDynamicScale](RenderTexture-useDynamicScale.md) | When this flag is set to true, render texture is set to be used by the Dynamic Resolution system. |
| [useDynamicScaleExplicit](RenderTexture-useDynamicScaleExplicit.md) | When this flag is set to true, render texture is set to be used by the Dynamic Resolution system. Scale is applied with an explicit call to ApplyDynamicScale |
| [useMipMap](RenderTexture-useMipMap.md) | Render texture has mipmaps when this flag is set. |
| [volumeDepth](RenderTexture-volumeDepth.md) | Volume extent of a 3D render texture or number of slices of array texture. |
| [vrUsage](RenderTexture-vrUsage.md) | If this RenderTexture is a VR eye texture used in stereoscopic rendering, this property decides what special rendering occurs, if any. |
| [width](RenderTexture-width.md) | The width of the render texture in pixels. |
| [anisoLevel](Texture-anisoLevel.md) | Defines the anisotropic filtering level of the Texture. |
| [filterMode](Texture-filterMode.md) | Filtering mode of the Texture. |
| [graphicsTexture](Texture-graphicsTexture.md) | GraphicsTexture that represents the texture resource uploaded to the graphics device. |
| [imageContentsHash](Texture-imageContentsHash.md) | The hash value of the Texture. |
| [isDataSRGB](Texture-isDataSRGB.md) | Returns true if the texture pixel data is in sRGB color space. |
| [isReadable](Texture-isReadable.md) | Whether Unity stores an additional copy of this texture's pixel data in CPU-addressable memory. |
| [mipMapBias](Texture-mipMapBias.md) | The mipmap bias of the Texture. |
| [mipmapCount](Texture-mipmapCount.md) | How many mipmap levels are in this Texture. |
| [updateCount](Texture-updateCount.md) | This counter is incremented when the Texture is updated. |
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
| [ApplyDynamicScale](RenderTexture.ApplyDynamicScale.md) | Applies the Dynamic Resolution system scale. |
| [ConvertToEquirect](RenderTexture.ConvertToEquirect.md) | Converts the render texture to equirectangular format (both stereoscopic or monoscopic equirect). The left eye will occupy the top half and the right eye will occupy the bottom. The monoscopic version will occupy the whole texture. Texture dimension must be of type TextureDimension.Cube. |
| [Create](RenderTexture.Create.md) | Actually creates the RenderTexture. |
| [DiscardContents](RenderTexture.DiscardContents.md) | Hint the GPU driver that the contents of the RenderTexture will not be used. |
| [GenerateMips](RenderTexture.GenerateMips.md) | Generate mipmap levels of a render texture. |
| [GetNativeDepthBufferPtr](RenderTexture.GetNativeDepthBufferPtr.md) | Retrieve a native (underlying graphics API) pointer to the depth buffer resource. |
| [IsCreated](RenderTexture.IsCreated.md) | Is the render texture actually created? |
| [Release](RenderTexture.Release.md) | Releases the RenderTexture. |
| [ResolveAntiAliasedSurface](RenderTexture.ResolveAntiAliasedSurface.md) | Force an antialiased render texture to be resolved. |
| [SetGlobalShaderProperty](RenderTexture.SetGlobalShaderProperty.md) | Assigns this RenderTexture as a global shader property named propertyName. |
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
| [GetTemporary](RenderTexture.GetTemporary.md) | Allocate a temporary render texture. |
| [ReleaseTemporary](RenderTexture.ReleaseTemporary.md) | Release a temporary texture allocated with GetTemporary. |
| [SupportsStencil](RenderTexture.SupportsStencil.md) | Does a RenderTexture have stencil buffer? |
| [SetGlobalAnisotropicFilteringLimits](Texture.SetGlobalAnisotropicFilteringLimits.md) | Sets Anisotropic limits. |
| [SetStreamingTextureMaterialDebugProperties](Texture.SetStreamingTextureMaterialDebugProperties.md) | This function sets mipmap streaming debug properties on all materials known by the mipmap streaming system. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
