---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Device.SystemInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Device.SystemInfo.html"
source_sha256: bbf6341c1d302ea5123499b9b31c7054a109ac50fd4ec7f46796227385bfe0cb
---

# SystemInfo

class in
UnityEngine.Device

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Access platform-specific system and hardware information.

This class has the same functionality as [SystemInfo](SystemInfo.md) and also mimics platform-specific behavior in the Unity Editor. Use it together with the Device Simulator to test platform-specific behaviors inside the Editor. Outside of the Editor, this class behaves exactly like the [SystemInfo](SystemInfo.md) class. Unity strips all simulation capabilities during the build process. Use the original [SystemInfo](SystemInfo.md) class if you work directly with the Unity Editor (for example, to create a custom Editor tool) and you don't need to use any simulated values.

### Static Properties

| Property | Description |
| --- | --- |
| [batteryLevel](Device.SystemInfo-batteryLevel.md) | This has the same functionality as SystemInfo.batteryLevel and also mimics platform-specific behavior in the Unity Editor. |
| [batteryStatus](Device.SystemInfo-batteryStatus.md) | This has the same functionality as SystemInfo.batteryStatus and also mimics platform-specific behavior in the Unity Editor. |
| [computeSubGroupSize](Device.SystemInfo-computeSubGroupSize.md) | This has the same functionality as SystemInfo.computeSubGroupSize and also mimics platform-specific behavior in the Unity Editor. |
| [constantBufferOffsetAlignment](Device.SystemInfo-constantBufferOffsetAlignment.md) | This has the same functionality as SystemInfo.constantBufferOffsetAlignment and also mimics platform-specific behavior in the Unity Editor. |
| [copyTextureSupport](Device.SystemInfo-copyTextureSupport.md) | This has the same functionality as SystemInfo.copyTextureSupport and also mimics platform-specific behavior in the Unity Editor. |
| [deviceModel](Device.SystemInfo-deviceModel.md) | This has the same functionality as SystemInfo.deviceModel and also mimics platform-specific behavior in the Unity Editor. |
| [deviceName](Device.SystemInfo-deviceName.md) | This has the same functionality as SystemInfo.deviceName and also mimics platform-specific behavior in the Unity Editor. |
| [deviceType](Device.SystemInfo-deviceType.md) | This has the same functionality as SystemInfo.deviceType and also mimics platform-specific behavior in the Unity Editor. |
| [deviceUniqueIdentifier](Device.SystemInfo-deviceUniqueIdentifier.md) | This has the same functionality as SystemInfo.deviceUniqueIdentifier and also mimics platform-specific behavior in the Unity Editor. |
| [foveatedRenderingCaps](Device.SystemInfo-foveatedRenderingCaps.md) | This has the same functionality as SystemInfo.foveatedRenderingCaps and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsDeviceID](Device.SystemInfo-graphicsDeviceID.md) | This has the same functionality as SystemInfo.graphicsDeviceID and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsDeviceName](Device.SystemInfo-graphicsDeviceName.md) | This has the same functionality as SystemInfo.graphicsDeviceName and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsDeviceType](Device.SystemInfo-graphicsDeviceType.md) | This has the same functionality as SystemInfo.graphicsDeviceType and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsDeviceVendor](Device.SystemInfo-graphicsDeviceVendor.md) | This has the same functionality as SystemInfo.graphicsDeviceVendor and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsDeviceVendorID](Device.SystemInfo-graphicsDeviceVendorID.md) | This has the same functionality as SystemInfo.graphicsDeviceVendorID and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsDeviceVersion](Device.SystemInfo-graphicsDeviceVersion.md) | This has the same functionality as SystemInfo.graphicsDeviceVersion and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsMemorySize](Device.SystemInfo-graphicsMemorySize.md) | This has the same functionality as SystemInfo.graphicsMemorySize and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsMultiThreaded](Device.SystemInfo-graphicsMultiThreaded.md) | This has the same functionality as SystemInfo.graphicsMultiThreaded and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsShaderLevel](Device.SystemInfo-graphicsShaderLevel.md) | This has the same functionality as SystemInfo.graphicsShaderLevel and also mimics platform-specific behavior in the Unity Editor. |
| [graphicsUVStartsAtTop](Device.SystemInfo-graphicsUVStartsAtTop.md) | This has the same functionality as SystemInfo.graphicsUVStartsAtTop and also mimics platform-specific behavior in the Unity Editor. |
| [hasDynamicUniformArrayIndexingInFragmentShaders](Device.SystemInfo-hasDynamicUniformArrayIndexingInFragmentShaders.md) | This has the same functionality as SystemInfo.hasDynamicUniformArrayIndexingInFragmentShaders and also mimics platform-specific behavior in the Unity Editor. |
| [hasHiddenSurfaceRemovalOnGPU](Device.SystemInfo-hasHiddenSurfaceRemovalOnGPU.md) | This has the same functionality as SystemInfo.hasHiddenSurfaceRemovalOnGPU and also mimics platform-specific behavior in the Unity Editor. |
| [hasMipMaxLevel](Device.SystemInfo-hasMipMaxLevel.md) | This has the same functionality as SystemInfo.hasMipMaxLevel and also mimics platform-specific behavior in the Unity Editor. |
| [hasTiledGPU](Device.SystemInfo-hasTiledGPU.md) | This has the same functionality as SystemInfo.hasTiledGPU and also mimics platform-specific behavior in the Unity Editor. |
| [hdrDisplaySupportFlags](Device.SystemInfo-hdrDisplaySupportFlags.md) | This has the same functionality as SystemInfo.hdrDisplaySupportFlags and also mimics platform-specific behavior in the Unity Editor. |
| [maxAnisotropyLevel](Device.SystemInfo-maxAnisotropyLevel.md) | This has the same functionality as SystemInfo.maxAnisotropyLevel and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeBufferInputsCompute](Device.SystemInfo-maxComputeBufferInputsCompute.md) | This has the same functionality as SystemInfo.maxComputeBufferInputsCompute and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeBufferInputsDomain](Device.SystemInfo-maxComputeBufferInputsDomain.md) | This has the same functionality as SystemInfo.maxComputeBufferInputsDomain and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeBufferInputsFragment](Device.SystemInfo-maxComputeBufferInputsFragment.md) | This has the same functionality as SystemInfo.maxComputeBufferInputsFragment and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeBufferInputsGeometry](Device.SystemInfo-maxComputeBufferInputsGeometry.md) | This has the same functionality as SystemInfo.maxComputeBufferInputsGeometry and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeBufferInputsHull](Device.SystemInfo-maxComputeBufferInputsHull.md) | This has the same functionality as SystemInfo.maxComputeBufferInputsHull and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeBufferInputsVertex](Device.SystemInfo-maxComputeBufferInputsVertex.md) | This has the same functionality as SystemInfo.maxComputeBufferInputsVertex and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeWorkGroupSize](Device.SystemInfo-maxComputeWorkGroupSize.md) | This has the same functionality as SystemInfo.maxComputeWorkGroupSize and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeWorkGroupSizeX](Device.SystemInfo-maxComputeWorkGroupSizeX.md) | This has the same functionality as SystemInfo.maxComputeWorkGroupSizeX and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeWorkGroupSizeY](Device.SystemInfo-maxComputeWorkGroupSizeY.md) | This has the same functionality as SystemInfo.maxComputeWorkGroupSizeY and also mimics platform-specific behavior in the Unity Editor. |
| [maxComputeWorkGroupSizeZ](Device.SystemInfo-maxComputeWorkGroupSizeZ.md) | This has the same functionality as SystemInfo.maxComputeWorkGroupSizeZ and also mimics platform-specific behavior in the Unity Editor. |
| [maxConstantBufferSize](Device.SystemInfo-maxConstantBufferSize.md) | This property mimics platform-specific behavior caused by SystemInfo.maxConstantBufferSize. Use this property for platform-specific testing in the Unity Editor. |
| [maxCubemapSize](Device.SystemInfo-maxCubemapSize.md) | This has the same functionality as SystemInfo.maxCubemapSize and also mimics platform-specific behavior in the Unity Editor. |
| [maxGraphicsBufferSize](Device.SystemInfo-maxGraphicsBufferSize.md) | The maximum size of a graphics buffer (GraphicsBuffer, ComputeBuffer, vertex/index buffer, etc.) in bytes (Read Only). |
| [maxTexture3DSize](Device.SystemInfo-maxTexture3DSize.md) | This has the same functionality as SystemInfo.maxTexture3DSize and also mimics platform-specific behavior in the Unity Editor. |
| [maxTextureArraySlices](Device.SystemInfo-maxTextureArraySlices.md) | This has the same functionality as SystemInfo.maxTextureArraySlices and also mimics platform-specific behavior in the Unity Editor. |
| [maxTextureSize](Device.SystemInfo-maxTextureSize.md) | This has the same functionality as SystemInfo.maxTextureSize and also mimics platform-specific behavior in the Unity Editor. |
| [maxTiledPixelStorageSize](Device.SystemInfo-maxTiledPixelStorageSize.md) | This has the same functionality as SystemInfo.maxTiledPixelStorageSize and also mimics platform-specific behavior in the Unity Editor. |
| [npotSupport](Device.SystemInfo-npotSupport.md) | This has the same functionality as SystemInfo.npotSupport and also mimics platform-specific behavior in the Unity Editor. |
| [operatingSystem](Device.SystemInfo-operatingSystem.md) | This has the same functionality as SystemInfo.operatingSystem and also mimics platform-specific behavior in the Unity Editor. |
| [operatingSystemFamily](Device.SystemInfo-operatingSystemFamily.md) | This has the same functionality as SystemInfo.operatingSystemFamily and also mimics platform-specific behavior in the Unity Editor. |
| [processorCount](Device.SystemInfo-processorCount.md) | This has the same functionality as SystemInfo.processorCount and also mimics platform-specific behavior in the Unity Editor. |
| [processorFrequency](Device.SystemInfo-processorFrequency.md) | This has the same functionality as SystemInfo.processorFrequency and also mimics platform-specific behavior in the Unity Editor. |
| [processorManufacturer](Device.SystemInfo-processorManufacturer.md) | This has the same functionality as SystemInfo.processorManufacturer and also mimics platform-specific behavior in the Unity Editor. |
| [processorModel](Device.SystemInfo-processorModel.md) | This has the same functionality as SystemInfo.processorModel and also mimics platform-specific behavior in the Unity Editor. |
| [processorType](Device.SystemInfo-processorType.md) | This has the same functionality as SystemInfo.processorType and also mimics platform-specific behavior in the Unity Editor. |
| [renderingThreadingMode](Device.SystemInfo-renderingThreadingMode.md) | This has the same functionality as SystemInfo.renderingThreadingMode and also mimics platform-specific behavior in the Unity Editor. |
| [supportedRandomWriteTargetCount](Device.SystemInfo-supportedRandomWriteTargetCount.md) | This has the same functionality as SystemInfo.supportedRandomWriteTargetCount and also mimics platform-specific behavior in the Unity Editor. |
| [supportedRenderTargetCount](Device.SystemInfo-supportedRenderTargetCount.md) | This has the same functionality as SystemInfo.supportedRenderTargetCount and also mimics platform-specific behavior in the Unity Editor. |
| [supports2DArrayTextures](Device.SystemInfo-supports2DArrayTextures.md) | This has the same functionality as SystemInfo.supports2DArrayTextures and also mimics platform-specific behavior in the Unity Editor. |
| [supports32bitsIndexBuffer](Device.SystemInfo-supports32bitsIndexBuffer.md) | This has the same functionality as SystemInfo.supports32bitsIndexBuffer and also mimics platform-specific behavior in the Unity Editor. |
| [supports3DRenderTextures](Device.SystemInfo-supports3DRenderTextures.md) | This has the same functionality as SystemInfo.supports3DRenderTextures and also mimics platform-specific behavior in the Unity Editor. |
| [supports3DTextures](Device.SystemInfo-supports3DTextures.md) | This has the same functionality as SystemInfo.supports3DTextures and also mimics platform-specific behavior in the Unity Editor. |
| [supportsAccelerometer](Device.SystemInfo-supportsAccelerometer.md) | This has the same functionality as SystemInfo.supportsAccelerometer and also mimics platform-specific behavior in the Unity Editor. |
| [supportsAnisotropicFilter](Device.SystemInfo-supportsAnisotropicFilter.md) | This has the same functionality as SystemInfo.supportsAnisotropicFilter and also mimics platform-specific behavior in the Unity Editor. |
| [supportsAsyncCompute](Device.SystemInfo-supportsAsyncCompute.md) | This has the same functionality as SystemInfo.supportsAsyncCompute and also mimics platform-specific behavior in the Unity Editor. |
| [supportsAsyncGPUReadback](Device.SystemInfo-supportsAsyncGPUReadback.md) | This has the same functionality as SystemInfo.supportsAsyncGPUReadback and also mimics platform-specific behavior in the Unity Editor. |
| [supportsAudio](Device.SystemInfo-supportsAudio.md) | This has the same functionality as SystemInfo.supportsAudio and also mimics platform-specific behavior in the Unity Editor. |
| [supportsCompressed3DTextures](Device.SystemInfo-supportsCompressed3DTextures.md) | This has the same functionality as SystemInfo.supportsCompressed3DTextures and also mimics platform-specific behavior in the Unity Editor. |
| [supportsComputeShaders](Device.SystemInfo-supportsComputeShaders.md) | This has the same functionality as SystemInfo.supportsComputeShaders and also mimics platform-specific behavior in the Unity Editor. |
| [supportsConservativeRaster](Device.SystemInfo-supportsConservativeRaster.md) | This has the same functionality as SystemInfo.supportsConservativeRaster and also mimics platform-specific behavior in the Unity Editor. |
| [supportsCubemapArrayTextures](Device.SystemInfo-supportsCubemapArrayTextures.md) | This has the same functionality as SystemInfo.supportsCubemapArrayTextures and also mimics platform-specific behavior in the Unity Editor. |
| [supportsDepthFetchInRenderPass](Device.SystemInfo-supportsDepthFetchInRenderPass.md) | Indicates whether RenderPass can use its depth attachment as input. (Read Only) |
| [supportsDynamicResolution](Device.SystemInfo-supportsDynamicResolution.md) | Indicates whether the platform supports dynamic resolution scaling. (Read Only) |
| [supportsGeometryShaders](Device.SystemInfo-supportsGeometryShaders.md) | This has the same functionality as SystemInfo.supportsGeometryShaders and also mimics platform-specific behavior in the Unity Editor. |
| [supportsGpuRecorder](Device.SystemInfo-supportsGpuRecorder.md) | This has the same functionality as SystemInfo.supportsGpuRecorder and also mimics platform-specific behavior in the Unity Editor. |
| [supportsGraphicsFence](Device.SystemInfo-supportsGraphicsFence.md) | This has the same functionality as SystemInfo.supportsGraphicsFence and also mimics platform-specific behavior in the Unity Editor. |
| [supportsGyroscope](Device.SystemInfo-supportsGyroscope.md) | This has the same functionality as SystemInfo.supportsGyroscope and also mimics platform-specific behavior in the Unity Editor. |
| [supportsHardwareQuadTopology](Device.SystemInfo-supportsHardwareQuadTopology.md) | This has the same functionality as SystemInfo.supportsHardwareQuadTopology and also mimics platform-specific behavior in the Unity Editor. |
| [supportsIndirectArgumentsBuffer](Device.SystemInfo-supportsIndirectArgumentsBuffer.md) | This property has the same functionality as SystemInfo.supportsIndirectArgumentsBuffer and also mimics platform-specific behavior in the Unity Editor. |
| [supportsIndirectDispatchRays](Device.SystemInfo-supportsIndirectDispatchRays.md) | This property has the same functionality as SystemInfo.supportsIndirectDispatchRays and also mimics platform-specific behavior in the Unity Editor. |
| [supportsInlineRayTracing](Device.SystemInfo-supportsInlineRayTracing.md) | This property has the same functionality as SystemInfo.supportsInlineRayTracing and also mimics platform-specific behavior in the Unity Editor. |
| [supportsInstancing](Device.SystemInfo-supportsInstancing.md) | This has the same functionality as SystemInfo.supportsInstancing and also mimics platform-specific behavior in the Unity Editor. |
| [supportsLocationService](Device.SystemInfo-supportsLocationService.md) | This has the same functionality as SystemInfo.supportsLocationService and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMachineLearning](Device.SystemInfo-supportsMachineLearning.md) | Checks if hardware acceleration of machine learning workloads is supported by the current system configuration. |
| [supportsMemorylessTextures](Device.SystemInfo-supportsMemorylessTextures.md) | This has the same functionality as SystemInfo.supportsMemorylessTextures and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMipStreaming](Device.SystemInfo-supportsMipStreaming.md) | This has the same functionality as SystemInfo.supportsMipStreaming and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMotionVectors](Device.SystemInfo-supportsMotionVectors.md) | This has the same functionality as SystemInfo.supportsMotionVectors and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMultisampleAutoResolve](Device.SystemInfo-supportsMultisampleAutoResolve.md) | This has the same functionality as SystemInfo.supportsMultisampleAutoResolve and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMultisampled2DArrayTextures](Device.SystemInfo-supportsMultisampled2DArrayTextures.md) | This has the same functionality as SystemInfo.supportsMultisampled2DArrayTextures and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMultisampledBackBuffer](Device.SystemInfo-supportsMultisampledBackBuffer.md) | This property has the same functionality as SystemInfo.supportsMultisampledBackBuffer and it also mimics platform-specific behavior in the Unity Editor. |
| [supportsMultisampledShaderResolve](Device.SystemInfo-supportsMultisampledShaderResolve.md) | This has the same functionality as SystemInfo.supportsMultisampledShaderResolve and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMultisampledTextures](Device.SystemInfo-supportsMultisampledTextures.md) | This has the same functionality as SystemInfo.supportsMultisampledTextures and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMultisampleResolveDepth](Device.SystemInfo-supportsMultisampleResolveDepth.md) | This property has the same functionality as SystemInfo.supportsMultisampleResolveDepth and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMultisampleResolveStencil](Device.SystemInfo-supportsMultisampleResolveStencil.md) | This property has the same functionality as SystemInfo.supportsMultisampleResolveStencil and also mimics platform-specific behavior in the Unity Editor. |
| [supportsMultiview](Device.SystemInfo-supportsMultiview.md) | This has the same functionality as SystemInfo.supportsMultiview and also mimics platform-specific behavior in the Unity Editor. |
| [supportsParallelPSOCreation](Device.SystemInfo-supportsParallelPSOCreation.md) | This has the same functionality as SystemInfo.supportsParallelPSOCreation and also mimics platform-specific behavior in the Unity Editor. |
| [supportsRawShadowDepthSampling](Device.SystemInfo-supportsRawShadowDepthSampling.md) | This has the same functionality as SystemInfo.supportsRawShadowDepthSampling and also mimics platform-specific behavior in the Unity Editor. |
| [supportsRayTracing](Device.SystemInfo-supportsRayTracing.md) | This has the same functionality as SystemInfo.supportsRayTracing and also mimics platform-specific behavior in the Unity Editor. |
| [supportsRayTracingShaders](Device.SystemInfo-supportsRayTracingShaders.md) | This has the same functionality as SystemInfo.supportsRayTracingShaders and also mimics platform-specific behavior in the Unity Editor. |
| [supportsRendering](Device.SystemInfo-supportsRendering.md) | This has the same functionality as SystemInfo.supportsRendering and also mimics platform-specific behavior in the Unity Editor. |
| [supportsRenderTargetArrayIndexFromVertexShader](Device.SystemInfo-supportsRenderTargetArrayIndexFromVertexShader.md) | This has the same functionality as SystemInfo.supportsRenderTargetArrayIndexFromVertexShader and also mimics platform-specific behavior in the Unity Editor. |
| [supportsSeparatedRenderTargetsBlend](Device.SystemInfo-supportsSeparatedRenderTargetsBlend.md) | This has the same functionality as SystemInfo.supportsSeparatedRenderTargetsBlend and also mimics platform-specific behavior in the Unity Editor. |
| [supportsSetConstantBuffer](Device.SystemInfo-supportsSetConstantBuffer.md) | This has the same functionality as SystemInfo.supportsSetConstantBuffer and also mimics platform-specific behavior in the Unity Editor. |
| [supportsShadows](Device.SystemInfo-supportsShadows.md) | This has the same functionality as SystemInfo.supportsShadows and also mimics platform-specific behavior in the Unity Editor. |
| [supportsSparseTextures](Device.SystemInfo-supportsSparseTextures.md) | This has the same functionality as SystemInfo.supportsSparseTextures and also mimics platform-specific behavior in the Unity Editor. |
| [supportsStoreAndResolveAction](Device.SystemInfo-supportsStoreAndResolveAction.md) | This property has the same functionality as SystemInfo.supportsStoreAndResolveAction and also shows platform-specific behavior in the Unity Editor. |
| [supportsTessellationShaders](Device.SystemInfo-supportsTessellationShaders.md) | This has the same functionality as SystemInfo.supportsTessellationShaders and also mimics platform-specific behavior in the Unity Editor. |
| [supportsTextureWrapMirrorOnce](Device.SystemInfo-supportsTextureWrapMirrorOnce.md) | This has the same functionality as SystemInfo.supportsTextureWrapMirrorOnce and also mimics platform-specific behavior in the Unity Editor. |
| [supportsVariableRateShading](Device.SystemInfo-supportsVariableRateShading.md) | This has the same functionality as SystemInfo.supportsVariableRateShading and also mimics platform-specific behavior in the Unity Editor. |
| [supportsVibration](Device.SystemInfo-supportsVibration.md) | This has the same functionality as SystemInfo.supportsVibration and also mimics platform-specific behavior in the Unity Editor. |
| [systemMemorySize](Device.SystemInfo-systemMemorySize.md) | This has the same functionality as SystemInfo.systemMemorySize and also mimics platform-specific behavior in the Unity Editor. |
| [unsupportedIdentifier](Device.SystemInfo-unsupportedIdentifier.md) | This has the same functionality as SystemInfo.unsupportedIdentifier. |
| [usesLoadStoreActions](Device.SystemInfo-usesLoadStoreActions.md) | This has the same functionality as SystemInfo.usesLoadStoreActions and also mimics platform-specific behavior in the Unity Editor. |
| [usesReversedZBuffer](Device.SystemInfo-usesReversedZBuffer.md) | This has the same functionality as SystemInfo.usesReversedZBuffer and also mimics platform-specific behavior in the Unity Editor. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetCompatibleFormat](Device.SystemInfo.GetCompatibleFormat.md) | This has the same functionality as SystemInfo.GetCompatibleFormat and also mimics platform-specific behavior in the Unity Editor. |
| [GetGraphicsFormat](Device.SystemInfo.GetGraphicsFormat.md) | This has the same functionality as SystemInfo.GetGraphicsFormat and also mimics platform-specific behavior in the Unity Editor. |
| [GetRenderTextureSupportedMSAASampleCount](Device.SystemInfo.GetRenderTextureSupportedMSAASampleCount.md) | This has the same functionality as SystemInfo.GetRenderTextureSupportedMSAASampleCount and also mimics platform-specific behavior in the Unity Editor. |
| [GetTiledRenderTargetStorageSize](Device.SystemInfo.GetTiledRenderTargetStorageSize.md) | This has the same functionality as SystemInfo.GetTiledRenderTargetStorageSize and also mimics platform-specific behavior in the Unity Editor. |
| [IsFormatSupported](Device.SystemInfo.IsFormatSupported.md) | This has the same functionality as SystemInfo.IsFormatSupported and also mimics platform-specific behavior in the Unity Editor. |
| [SupportsBlendingOnRenderTextureFormat](Device.SystemInfo.SupportsBlendingOnRenderTextureFormat.md) | This has the same functionality as SystemInfo.SupportsBlendingOnRenderTextureFormat and also mimics platform-specific behavior in the Unity Editor. |
| [SupportsRandomWriteOnRenderTextureFormat](Device.SystemInfo.SupportsRandomWriteOnRenderTextureFormat.md) | This has the same functionality as SystemInfo.SupportsRandomWriteOnRenderTextureFormat. At the moment, the Device Simulator doesn't support simulation of this method. |
| [SupportsRenderTextureFormat](Device.SystemInfo.SupportsRenderTextureFormat.md) | This has the same functionality as SystemInfo.SupportsRenderTextureFormat and also mimics platform-specific behavior in the Unity Editor. |
| [SupportsTextureFormat](Device.SystemInfo.SupportsTextureFormat.md) | This has the same functionality as SystemInfo.SupportsTextureFormat and also mimics platform-specific behavior in the Unity Editor. |
| [SupportsTypedUAVShaderLoadStoreOnGraphicsFormat](Device.SystemInfo.SupportsTypedUAVShaderLoadStoreOnGraphicsFormat.md) | This has the same functionality as SystemInfo.SupportsTypedUAVShaderLoadStoreOnGraphicsFormat and also mimics platform-specific behavior in the Unity Editor. |
| [SupportsVertexAttributeFormat](Device.SystemInfo.SupportsVertexAttributeFormat.md) | This has the same functionality as SystemInfo.SupportsVertexAttributeFormat and also mimics platform-specific behavior in the Unity Editor. |
