---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.html"
source_sha256: a92b111f25598635eb2ce27710a84811f354649cc4b3a918182605a6aab52978
---

# SystemInfo

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Access system and hardware information.

Use this class to figure out capabilities of the underlying platform and hardware. For example, you can check which [RenderTexture](RenderTexture.md) formats are supported ([SupportsRenderTextureFormat](SystemInfo.SupportsRenderTextureFormat.md)), how many CPU threads are available ([processorCount](SystemInfo-processorCount.md)), and so on.

### Static Properties

| Property | Description |
| --- | --- |
| [batteryLevel](SystemInfo-batteryLevel.md) | The current battery level (Read Only). |
| [batteryStatus](SystemInfo-batteryStatus.md) | Returns the current status of the device's battery (Read Only). |
| [computeSubGroupSize](SystemInfo-computeSubGroupSize.md) | Size of the compute thread group that supports efficient memory sharing on the GPU (Read Only). |
| [constantBufferOffsetAlignment](SystemInfo-constantBufferOffsetAlignment.md) | Minimum buffer offset (in bytes) when binding a constant buffer using Shader.SetConstantBuffer or Material.SetConstantBuffer. |
| [copyTextureSupport](SystemInfo-copyTextureSupport.md) | Support for various Graphics.CopyTexture cases (Read Only). |
| [deviceModel](SystemInfo-deviceModel.md) | The model of the device (Read Only). |
| [deviceName](SystemInfo-deviceName.md) | The user defined name of the device (Read Only). |
| [deviceType](SystemInfo-deviceType.md) | Returns the kind of device the application is running on (Read Only). |
| [deviceUniqueIdentifier](SystemInfo-deviceUniqueIdentifier.md) | A unique device identifier. It's guaranteed to be unique for every device (Read Only). |
| [foveatedRenderingCaps](SystemInfo-foveatedRenderingCaps.md) | The foveated rendering technique supported on this platform. |
| [graphicsDeviceID](SystemInfo-graphicsDeviceID.md) | The identifier code of the graphics device (Read Only). |
| [graphicsDeviceName](SystemInfo-graphicsDeviceName.md) | The name of the graphics device (Read Only). |
| [graphicsDeviceType](SystemInfo-graphicsDeviceType.md) | The graphics API type used by the graphics device (Read Only). |
| [graphicsDeviceVendor](SystemInfo-graphicsDeviceVendor.md) | The vendor of the graphics device (Read Only). |
| [graphicsDeviceVendorID](SystemInfo-graphicsDeviceVendorID.md) | The identifier code of the graphics device vendor (Read Only). |
| [graphicsDeviceVersion](SystemInfo-graphicsDeviceVersion.md) | The graphics API type and driver version used by the graphics device (Read Only). |
| [graphicsMemorySize](SystemInfo-graphicsMemorySize.md) | Approximate amount of graphics memory available on the device, in MB. |
| [graphicsMultiThreaded](SystemInfo-graphicsMultiThreaded.md) | Is graphics device using multi-threaded rendering (Read Only)? |
| [graphicsShaderLevel](SystemInfo-graphicsShaderLevel.md) | Graphics device shader capability level (Read Only). |
| [graphicsUVStartsAtTop](SystemInfo-graphicsUVStartsAtTop.md) | Returns true if the texture UV coordinate convention for this platform has Y starting at the top of the image. |
| [hasDynamicUniformArrayIndexingInFragmentShaders](SystemInfo-hasDynamicUniformArrayIndexingInFragmentShaders.md) | Returns true when the GPU has native support for indexing uniform arrays in fragment shaders without restrictions. |
| [hasHiddenSurfaceRemovalOnGPU](SystemInfo-hasHiddenSurfaceRemovalOnGPU.md) | True if the GPU supports hidden surface removal. |
| [hasMipMaxLevel](SystemInfo-hasMipMaxLevel.md) | Returns true if the GPU supports partial mipmap chains (Read Only). |
| [hasTiledGPU](SystemInfo-hasTiledGPU.md) | Returns true when the GPU uses tiled rendering. |
| [hdrDisplaySupportFlags](SystemInfo-hdrDisplaySupportFlags.md) | Returns a bitwise combination of HDRDisplaySupportFlags describing the support for HDR displays on the system. |
| [maxAnisotropyLevel](SystemInfo-maxAnisotropyLevel.md) | Returns the maximum anisotropic level for anisotropic filtering that is supported on the device. |
| [maxComputeBufferInputsCompute](SystemInfo-maxComputeBufferInputsCompute.md) | Determines how many compute buffers Unity supports simultaneously in a compute shader for reading. (Read Only) |
| [maxComputeBufferInputsDomain](SystemInfo-maxComputeBufferInputsDomain.md) | Determines how many compute buffers Unity supports simultaneously in a domain shader for reading. (Read Only) |
| [maxComputeBufferInputsFragment](SystemInfo-maxComputeBufferInputsFragment.md) | Determines how many compute buffers Unity supports simultaneously in a fragment shader for reading. (Read Only) |
| [maxComputeBufferInputsGeometry](SystemInfo-maxComputeBufferInputsGeometry.md) | Determines how many compute buffers Unity supports simultaneously in a geometry shader for reading. (Read Only) |
| [maxComputeBufferInputsHull](SystemInfo-maxComputeBufferInputsHull.md) | Determines how many compute buffers Unity supports simultaneously in a hull shader for reading. (Read Only) |
| [maxComputeBufferInputsVertex](SystemInfo-maxComputeBufferInputsVertex.md) | Determines how many compute buffers Unity supports simultaneously in a vertex shader for reading. (Read Only) |
| [maxComputeWorkGroupSize](SystemInfo-maxComputeWorkGroupSize.md) | The largest total number of invocations in a single local work group that can be dispatched to a compute shader (Read Only). |
| [maxComputeWorkGroupSizeX](SystemInfo-maxComputeWorkGroupSizeX.md) | The maximum number of work groups that a compute shader can use in X dimension (Read Only). |
| [maxComputeWorkGroupSizeY](SystemInfo-maxComputeWorkGroupSizeY.md) | The maximum number of work groups that a compute shader can use in Y dimension (Read Only). |
| [maxComputeWorkGroupSizeZ](SystemInfo-maxComputeWorkGroupSizeZ.md) | The maximum number of work groups that a compute shader can use in Z dimension (Read Only). |
| [maxConstantBufferSize](SystemInfo-maxConstantBufferSize.md) | The maximum size of a constant buffer binding (Read Only). |
| [maxCubemapSize](SystemInfo-maxCubemapSize.md) | Maximum cubemap texture size in pixels (Read Only). |
| [maxGraphicsBufferSize](SystemInfo-maxGraphicsBufferSize.md) | The maximum size of a graphics buffer (GraphicsBuffer, ComputeBuffer, vertex/index buffer, etc.) in bytes (Read Only). |
| [maxTexture3DSize](SystemInfo-maxTexture3DSize.md) | Maximum 3D texture size in pixels (Read Only). |
| [maxTextureArraySlices](SystemInfo-maxTextureArraySlices.md) | Maximum number of slices in a Texture array (Read Only). |
| [maxTextureSize](SystemInfo-maxTextureSize.md) | Maximum texture size in pixels (Read Only). |
| [maxTiledPixelStorageSize](SystemInfo-maxTiledPixelStorageSize.md) | Returns the maximum per-pixel storage size in bytes for Multiple Render Targets (MRT) in tile or render target memory on the current platform. |
| [npotSupport](SystemInfo-npotSupport.md) | What NPOT (non-power of two size) texture support does the GPU provide? (Read Only) |
| [operatingSystem](SystemInfo-operatingSystem.md) | Operating system name with version (Read Only). |
| [operatingSystemFamily](SystemInfo-operatingSystemFamily.md) | Returns the operating system family the game is running on (Read Only). |
| [processorCount](SystemInfo-processorCount.md) | Number of processors present (Read Only). |
| [processorFrequency](SystemInfo-processorFrequency.md) | The processor frequency of the device in MHz (Read Only). |
| [processorManufacturer](SystemInfo-processorManufacturer.md) | Specifies the manufacturer name of the processor in the user's device (Read Only). |
| [processorModel](SystemInfo-processorModel.md) | Specifies the model name of the processor in the user's device (Read Only). |
| [processorType](SystemInfo-processorType.md) | Processor name (Read Only). |
| [renderingThreadingMode](SystemInfo-renderingThreadingMode.md) | Application's actual rendering threading mode (Read Only). |
| [supportedRandomWriteTargetCount](SystemInfo-supportedRandomWriteTargetCount.md) | The maximum number of random write targets (UAV) that Unity supports simultaneously. (Read Only) |
| [supportedRenderTargetCount](SystemInfo-supportedRenderTargetCount.md) | How many simultaneous render targets (MRTs) are supported? (Read Only) |
| [supports2DArrayTextures](SystemInfo-supports2DArrayTextures.md) | Are 2D Array textures supported? (Read Only) |
| [supports32bitsIndexBuffer](SystemInfo-supports32bitsIndexBuffer.md) | Are 32-bit index buffers supported? (Read Only) |
| [supports3DRenderTextures](SystemInfo-supports3DRenderTextures.md) | Are 3D (volume) RenderTextures supported? (Read Only) |
| [supports3DTextures](SystemInfo-supports3DTextures.md) | Are 3D (volume) textures supported? (Read Only) |
| [supportsAccelerometer](SystemInfo-supportsAccelerometer.md) | Is an accelerometer available on the device? |
| [supportsAnisotropicFilter](SystemInfo-supportsAnisotropicFilter.md) | Returns true when anisotropic filtering is supported on the device. |
| [supportsAsyncCompute](SystemInfo-supportsAsyncCompute.md) | Returns true when the platform supports asynchronous compute queues and false if otherwise. |
| [supportsAsyncGPUReadback](SystemInfo-supportsAsyncGPUReadback.md) | Returns true if asynchronous readback of GPU data is available for this device and false otherwise. |
| [supportsAudio](SystemInfo-supportsAudio.md) | Is there an Audio device available for playback? (Read Only) |
| [supportsCompressed3DTextures](SystemInfo-supportsCompressed3DTextures.md) | Are compressed formats for 3D (volume) textures supported? (Read Only). |
| [supportsComputeShaders](SystemInfo-supportsComputeShaders.md) | Are compute shaders supported? (Read Only) |
| [supportsConservativeRaster](SystemInfo-supportsConservativeRaster.md) | Is conservative rasterization supported? (Read Only) |
| [supportsCubemapArrayTextures](SystemInfo-supportsCubemapArrayTextures.md) | Are Cubemap Array textures supported? (Read Only) |
| [supportsDepthFetchInRenderPass](SystemInfo-supportsDepthFetchInRenderPass.md) | Indicates whether RenderPass can use its depth attachment as input. (Read Only) |
| [supportsDynamicResolution](SystemInfo-supportsDynamicResolution.md) | Indicates whether the platform supports dynamic resolution scaling. (Read Only) |
| [supportsGeometryShaders](SystemInfo-supportsGeometryShaders.md) | Are geometry shaders supported? (Read Only) |
| [supportsGpuRecorder](SystemInfo-supportsGpuRecorder.md) | Specifies whether the current platform supports the GPU Recorder or not. (Read Only). |
| [supportsGraphicsFence](SystemInfo-supportsGraphicsFence.md) | true if the platform supports GraphicsFences, otherwise false. |
| [supportsGyroscope](SystemInfo-supportsGyroscope.md) | Is a gyroscope available on the device? |
| [supportsHardwareQuadTopology](SystemInfo-supportsHardwareQuadTopology.md) | Does the hardware support quad topology? (Read Only) |
| [supportsIndirectArgumentsBuffer](SystemInfo-supportsIndirectArgumentsBuffer.md) | Returns true if the graphics system supports GPU draw calls with indirect argument buffers. (Read Only) |
| [supportsIndirectDispatchRays](SystemInfo-supportsIndirectDispatchRays.md) | Returns true if the graphics system supports indirect ray tracing dispatch. (Read Only) |
| [supportsInlineRayTracing](SystemInfo-supportsInlineRayTracing.md) | Is inline ray tracing (ray query) supported? (Read Only) |
| [supportsInstancing](SystemInfo-supportsInstancing.md) | Is GPU draw call instancing supported? (Read Only) |
| [supportsLocationService](SystemInfo-supportsLocationService.md) | Is the device capable of reporting its location? |
| [supportsMachineLearning](SystemInfo-supportsMachineLearning.md) | Checks if hardware acceleration of machine learning workloads is supported by the current system configuration. |
| [supportsMemorylessTextures](SystemInfo-supportsMemorylessTextures.md) | A boolean property that indicates whether memoryless textures are supported (true if supported, false if not supported). |
| [supportsMipStreaming](SystemInfo-supportsMipStreaming.md) | Is streaming of texture mip maps supported? (Read Only) |
| [supportsMotionVectors](SystemInfo-supportsMotionVectors.md) | Whether motion vectors are supported on this platform. |
| [supportsMultisampleAutoResolve](SystemInfo-supportsMultisampleAutoResolve.md) | Returns true if multisampled textures are resolved automatically |
| [supportsMultisampled2DArrayTextures](SystemInfo-supportsMultisampled2DArrayTextures.md) | Boolean that indicates whether multisampled texture arrays are supported (true if supported, false if not supported). |
| [supportsMultisampledBackBuffer](SystemInfo-supportsMultisampledBackBuffer.md) | A boolean property that indicates whether multi-sampled back buffer is supported (true if supported, false if not supported). |
| [supportsMultisampledShaderResolve](SystemInfo-supportsMultisampledShaderResolve.md) | A Boolean that indicates whether the final sub pass of a multi-sampled native render pass can write to a single-sampled output attachment. |
| [supportsMultisampledTextures](SystemInfo-supportsMultisampledTextures.md) | Returns a value of 1 or higher if multisampled textures are supported. (Read Only) |
| [supportsMultisampleResolveDepth](SystemInfo-supportsMultisampleResolveDepth.md) | Returns true if the platform supports multisample resolve of depth textures. |
| [supportsMultisampleResolveStencil](SystemInfo-supportsMultisampleResolveStencil.md) | Returns true if the platform supports multisample resolve of stencil textures. Otherwise, returns false. |
| [supportsMultiview](SystemInfo-supportsMultiview.md) | Boolean that indicates whether Multiview is supported (true if supported, false if not supported). (Read Only) |
| [supportsParallelPSOCreation](SystemInfo-supportsParallelPSOCreation.md) | Returns true if parallel PSO creation is available for this device and false otherwise. |
| [supportsRawShadowDepthSampling](SystemInfo-supportsRawShadowDepthSampling.md) | Is sampling raw depth from shadowmaps supported? (Read Only) |
| [supportsRayTracing](SystemInfo-supportsRayTracing.md) | Checks if any ray tracing features are supported by the current system configuration. (Read Only) |
| [supportsRayTracingShaders](SystemInfo-supportsRayTracingShaders.md) | Checks if ray tracing shaders are supported by the current system configuration. (Read Only) |
| [supportsRendering](SystemInfo-supportsRendering.md) | Returns true when the platform supports rendering and there is a graphics device available. |
| [supportsRenderTargetArrayIndexFromVertexShader](SystemInfo-supportsRenderTargetArrayIndexFromVertexShader.md) | Boolean that indicates if SV\_RenderTargetArrayIndex can be used in a vertex shader (true if it can be used, false if not). |
| [supportsSeparatedRenderTargetsBlend](SystemInfo-supportsSeparatedRenderTargetsBlend.md) | Returns true when the platform supports different blend modes when rendering to multiple render targets, or false otherwise. |
| [supportsSetConstantBuffer](SystemInfo-supportsSetConstantBuffer.md) | Does the current renderer support binding constant buffers directly? (Read Only) |
| [supportsShadows](SystemInfo-supportsShadows.md) | Are built-in shadows supported? (Read Only) |
| [supportsSparseTextures](SystemInfo-supportsSparseTextures.md) | Are sparse textures supported? (Read Only) |
| [supportsStoreAndResolveAction](SystemInfo-supportsStoreAndResolveAction.md) | This property is true if the graphics API of the target build platform takes RenderBufferStoreAction.StoreAndResolve into account, false if otherwise. |
| [supportsTessellationShaders](SystemInfo-supportsTessellationShaders.md) | Are tessellation shaders supported? (Read Only) |
| [supportsTextureWrapMirrorOnce](SystemInfo-supportsTextureWrapMirrorOnce.md) | Returns a value of 1 or higher if the 'Mirror Once' texture wrap mode is supported. (Read Only) |
| [supportsVariableRateShading](SystemInfo-supportsVariableRateShading.md) | Does the device supports variable rate shading? (Read Only) |
| [supportsVibration](SystemInfo-supportsVibration.md) | Is the device capable of providing the user haptic feedback by vibration? |
| [systemMemorySize](SystemInfo-systemMemorySize.md) | Amount of system memory present (Read Only). |
| [unsupportedIdentifier](SystemInfo-unsupportedIdentifier.md) | Value returned by SystemInfo string properties which are not supported on the current platform. |
| [usesLoadStoreActions](SystemInfo-usesLoadStoreActions.md) | True if the Graphics API takes RenderBufferLoadAction and RenderBufferStoreAction into account, false if otherwise. |
| [usesReversedZBuffer](SystemInfo-usesReversedZBuffer.md) | This property is true if the current platform uses a reversed depth buffer (where values range from 1 at the near plane and 0 at far plane), and false if the depth buffer is normal (0 is near, 1 is far). (Read Only) |

### Static Methods

| Method | Description |
| --- | --- |
| [GetCompatibleFormat](SystemInfo.GetCompatibleFormat.md) | Returns a format supported by the platform for the specified usage. |
| [GetGraphicsFormat](SystemInfo.GetGraphicsFormat.md) | Returns the platform-specific GraphicsFormat that is associated with the DefaultFormat. |
| [GetRenderTextureSupportedMSAASampleCount](SystemInfo.GetRenderTextureSupportedMSAASampleCount.md) | Checks if the target platform supports the MSAA samples count in the RenderTextureDescriptor argument. |
| [GetTiledRenderTargetStorageSize](SystemInfo.GetTiledRenderTargetStorageSize.md) | Returns the per-pixel storage size in bytes for a render target of the given GraphicsFormat on the current platform. |
| [IsFormatSupported](SystemInfo.IsFormatSupported.md) | Verifies that the specified graphics format is supported for the specified usage. |
| [SupportsBlendingOnRenderTextureFormat](SystemInfo.SupportsBlendingOnRenderTextureFormat.md) | Is blending supported on render texture format? |
| [SupportsRandomWriteOnRenderTextureFormat](SystemInfo.SupportsRandomWriteOnRenderTextureFormat.md) | Tests if a RenderTextureFormat can be used with RenderTexture.enableRandomWrite. |
| [SupportsRenderTextureFormat](SystemInfo.SupportsRenderTextureFormat.md) | Is render texture format supported? |
| [SupportsTextureFormat](SystemInfo.SupportsTextureFormat.md) | Is texture format supported on this device? |
| [SupportsTypedUAVShaderLoadStoreOnGraphicsFormat](SystemInfo.SupportsTypedUAVShaderLoadStoreOnGraphicsFormat.md) | Tests if a GraphicsFormat can be used for typed UAV shader load/store on current hardware. |
| [SupportsVertexAttributeFormat](SystemInfo.SupportsVertexAttributeFormat.md) | Indicates whether the given combination of a vertex attribute format and dimension is supported on this device. |
