---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.html"
source_sha256: b269a97e3f5065776e644b3b48ce9ce83794614e60c78637ee46ec816f25dbb3
---

# PlayerSettings

class in
UnityEditor

/

Inherits from:[Object](Object.md)

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp

```

### Description

Use Player settings to define how Unity builds and displays your final application.

### Static Properties

| Property | Description |
| --- | --- |
| [accelerometerFrequency](PlayerSettings-accelerometerFrequency.md) | Accelerometer update frequency. |
| [advancedLicense](PlayerSettings-advancedLicense.md) | Is the advanced version being used? |
| [allowedAutorotateToLandscapeLeft](PlayerSettings-allowedAutorotateToLandscapeLeft.md) | Is auto-rotation to landscape left supported? |
| [allowedAutorotateToLandscapeRight](PlayerSettings-allowedAutorotateToLandscapeRight.md) | Is auto-rotation to landscape right supported? |
| [allowedAutorotateToPortrait](PlayerSettings-allowedAutorotateToPortrait.md) | Is auto-rotation to portrait supported? |
| [allowedAutorotateToPortraitUpsideDown](PlayerSettings-allowedAutorotateToPortraitUpsideDown.md) | Is auto-rotation to portrait upside-down supported? |
| [allowFullscreenSwitch](PlayerSettings-allowFullscreenSwitch.md) | Enable to allow users to switch between full-screen and windowed mode using OS-specific keyboard shortcuts. |
| [allowHDRDisplaySupport](PlayerSettings-allowHDRDisplaySupport.md) | Prepare the application to encode images for an HDR display. |
| [allowUnsafeCode](PlayerSettings-allowUnsafeCode.md) | Allow unsafe C# code to be compiled for predefined assemblies. |
| [applicationIdentifier](PlayerSettings-applicationIdentifier.md) | The application identifier for the currently selected build target. |
| [audioSpatialExperience](PlayerSettings-audioSpatialExperience.md) | Determines if the Unity app's final mixed audio stream is spatialized. |
| [bakeCollisionMeshes](PlayerSettings-bakeCollisionMeshes.md) | Pre bake collision meshes on player build. |
| [bundleVersion](PlayerSettings-bundleVersion.md) | The application’s global version number string. |
| [colorSpace](PlayerSettings-colorSpace.md) | Set the rendering color space for the current project. |
| [companyName](PlayerSettings-companyName.md) | The name of your company. |
| [cursorHotspot](PlayerSettings-cursorHotspot.md) | Default cursor's click position in pixels from the top left corner of the cursor image. |
| [d3D12DeviceFilterListAsset](PlayerSettings-d3D12DeviceFilterListAsset.md) | Specifies an D3D12DeviceFilterLists asset which provides filtering criteria for allowing or denying Windows devices from using D3D12 API and selecting Graphics Jobs mode when running Unity applications. |
| [dedicatedServerOptimizations](PlayerSettings-dedicatedServerOptimizations.md) | Performs additional optimizations on Dedicated Server builds. |
| [defaultCursor](PlayerSettings-defaultCursor.md) | The default cursor for your application. |
| [defaultInterfaceOrientation](PlayerSettings-defaultInterfaceOrientation.md) | Default screen orientation for mobiles. |
| [defaultScreenHeight](PlayerSettings-defaultScreenHeight.md) | Default vertical dimension of stand-alone player window. |
| [defaultScreenWidth](PlayerSettings-defaultScreenWidth.md) | Default horizontal dimension of stand-alone player window. |
| [defaultWebScreenHeight](PlayerSettings-defaultWebScreenHeight.md) | Default vertical dimension of web player window. |
| [defaultWebScreenWidth](PlayerSettings-defaultWebScreenWidth.md) | Default horizontal dimension of web player window. |
| [enable360StereoCapture](PlayerSettings-enable360StereoCapture.md) | Enable 360 Stereo Capture support on the current build target. |
| [enableCrashReportAPI](PlayerSettings-enableCrashReportAPI.md) | Enables CrashReport API. |
| [enableFrameTimingStats](PlayerSettings-enableFrameTimingStats.md) | Enable frame timing statistics. |
| [enableInternalProfiler](PlayerSettings-enableInternalProfiler.md) | Enables internal profiler. |
| [enableMetalAPIValidation](PlayerSettings-enableMetalAPIValidation.md) | Enables Metal API validation in the Editor. |
| [enableOpenGLProfilerGPURecorders](PlayerSettings-enableOpenGLProfilerGPURecorders.md) | Enable ProfilerRecorder usage to record GPU timings when rendering with OpenGL. |
| [forceSingleInstance](PlayerSettings-forceSingleInstance.md) | Restrict standalone players to a single concurrent running instance. |
| [fullScreenMode](PlayerSettings-fullScreenMode.md) | Platform agnostic setting to define fullscreen behavior. Not all platforms support all modes. |
| [gcIncremental](PlayerSettings-gcIncremental.md) | Allows you to enable or disable incremental mode for garbage collection. |
| [gpuSkinning](PlayerSettings-gpuSkinning.md) | Marked for deprecation in the future. Use PlayerSettings.meshDeformation instead. |
| [graphicsJobMode](PlayerSettings-graphicsJobMode.md) | Selects the graphics job mode to use on platforms that support Native, Legacy and Split graphics jobs. |
| [graphicsJobs](PlayerSettings-graphicsJobs.md) | Enable graphics jobs (multi threaded rendering). |
| [hdrBitDepth](PlayerSettings-hdrBitDepth.md) | The number of bits in each color channel for swap chain buffers. |
| [insecureHttpOption](PlayerSettings-insecureHttpOption.md) | Determines if plain text HTTP connections are allowed. |
| [legacyClampBlendShapeWeights](PlayerSettings-legacyClampBlendShapeWeights.md) | Defines whether the BlendShape weight range in SkinnedMeshRenderers is clamped. |
| [logObjCUncaughtExceptions](PlayerSettings-logObjCUncaughtExceptions.md) | Are ObjC uncaught exceptions logged? |
| [macRetinaSupport](PlayerSettings-macRetinaSupport.md) | Enable Retina support for macOS. |
| [meshDeformation](PlayerSettings-meshDeformation.md) | Specifies which method Unity uses to process mesh deformations for skinning. |
| [mipStripping](PlayerSettings-mipStripping.md) | Enable mip stripping for all platforms. |
| [MTRendering](PlayerSettings.MTRendering.md) | Is multi-threaded rendering enabled? |
| [muteOtherAudioSources](PlayerSettings-muteOtherAudioSources.md) | Stops or allows audio from other applications to play in the background while your Unity application is running. |
| [openGLRequireES31](PlayerSettings-openGLRequireES31.md) | Specifies whether the application requires OpenGL ES 3.1 support. |
| [openGLRequireES31AEP](PlayerSettings-openGLRequireES31AEP.md) | Specifies whether the application requires OpenGL ES 3.1 AEP support. |
| [openGLRequireES32](PlayerSettings-openGLRequireES32.md) | Specifies whether the application requires OpenGL ES 3.2 support. |
| [preserveFramebufferAlpha](PlayerSettings-preserveFramebufferAlpha.md) | When enabled, preserves the alpha value in the framebuffer to support rendering over native UI. |
| [productGUID](PlayerSettings-productGUID.md) | Returns a unique project ID. |
| [productName](PlayerSettings-productName.md) | The name of your product. |
| [resetResolutionOnWindowResize](PlayerSettings-resetResolutionOnWindowResize.md) | Indicates whether to reset the application's screen resolution when the native window size changes. |
| [resizableWindow](PlayerSettings-resizableWindow.md) | Use resizable window in standalone player builds. |
| [runInBackground](PlayerSettings-runInBackground.md) | If enabled, your game will continue to run after lost focus. |
| [spriteBatchVertexThreshold](PlayerSettings-spriteBatchVertexThreshold.md) | Specifies the max vertex limit for Sprite batching. |
| [statusBarHidden](PlayerSettings-statusBarHidden.md) | Returns if status bar should be hidden. Supported on iOS only; on Android, the status bar is always hidden. |
| [stereoRenderingPath](PlayerSettings-stereoRenderingPath.md) | Active stereo rendering path |
| [strictShaderVariantMatching](PlayerSettings-strictShaderVariantMatching.md) | Enable strict shader variant matching in the player. |
| [stripEngineCode](PlayerSettings-stripEngineCode.md) | Remove unused Engine code from your build (IL2CPP-only). |
| [stripUnusedMeshComponents](PlayerSettings-stripUnusedMeshComponents.md) | Should unused Mesh components be excluded from game build? |
| [suppressCommonWarnings](PlayerSettings-suppressCommonWarnings.md) | Suppresses common C# warnings. |
| [tvOSBundleVersion](PlayerSettings-tvOSBundleVersion.md) | Application bundle version for the TVOS platform. |
| [use32BitDisplayBuffer](PlayerSettings-use32BitDisplayBuffer.md) | 32-bit Display Buffer is used. |
| [useAnimatedAutorotation](PlayerSettings-useAnimatedAutorotation.md) | Let the OS autorotate the screen as the device orientation changes. |
| [useFlipModelSwapchain](PlayerSettings-useFlipModelSwapchain.md) | Use DXGI flip model swap chain for D3D11. |
| [useHDRDisplay](PlayerSettings-useHDRDisplay.md) | Switch the main display to HDR mode (if available). |
| [useMacAppStoreValidation](PlayerSettings-useMacAppStoreValidation.md) | Enable receipt validation for the Mac App Store. |
| [usePlayerLog](PlayerSettings-usePlayerLog.md) | Write a log file with debugging information. |
| [virtualRealitySplashScreen](PlayerSettings-virtualRealitySplashScreen.md) | Virtual Reality specific splash screen. |
| [visibleInBackground](PlayerSettings-visibleInBackground.md) | On Windows, shows the application in the background if the Fullscreen Windowed mode is used. |
| [visionOSBundleVersion](PlayerSettings-visionOSBundleVersion.md) | Application bundle version for the VisionOS platform. |
| [vulkanEnableLateAcquireNextImage](PlayerSettings-vulkanEnableLateAcquireNextImage.md) | Delays acquiring the swapchain image until after the frame is rendered. |
| [vulkanEnablePreTransform](PlayerSettings-vulkanEnablePreTransform.md) | Applies the display rotation during rendering. |
| [vulkanEnableSetSRGBWrite](PlayerSettings-vulkanEnableSetSRGBWrite.md) | Enables the ability to toggle sRGB write mode on Vulkan framebuffers. |
| [vulkanNumSwapchainBuffers](PlayerSettings-vulkanNumSwapchainBuffers.md) | Set the number of swapchain buffers used when rendering with Vulkan. |
| [windowsGamepadBackendHint](PlayerSettings-windowsGamepadBackendHint.md) | Specifies the desired Windows API to be used for input. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetAdditionalCompilerArguments](PlayerSettings.GetAdditionalCompilerArguments.md) | Gets an array of additional compiler arguments set for a specific NamedBuildTarget. |
| [GetAdditionalIl2CppArgs](PlayerSettings.GetAdditionalIl2CppArgs.md) | Obtain the additional arguments passed to the IL2CPP compiler during the player build process. |
| [GetApiCompatibilityLevel](PlayerSettings.GetApiCompatibilityLevel.md) | Gets .NET API compatibility level for specified build target. |
| [GetApplicationIdentifier](PlayerSettings.GetApplicationIdentifier.md) | Get the application identifier for the specified platform. |
| [GetArchitecture](PlayerSettings.GetArchitecture.md) | Gets the architecture for the given build target. |
| [GetCaptureStartupLogs](PlayerSettings.GetCaptureStartupLogs.md) | Returns whether a given build target is configured to capture startuplogs |
| [GetDefaultScriptingBackend](PlayerSettings.GetDefaultScriptingBackend.md) | Returns the default ScriptingImplementation for the build target you select. |
| [GetDefaultShaderChunkCount](PlayerSettings.GetDefaultShaderChunkCount.md) | Gets the default limit on the number of shader variant chunks Unity loads and keeps in memory. |
| [GetDefaultShaderChunkSizeInMB](PlayerSettings.GetDefaultShaderChunkSizeInMB.md) | Gets the default size for compressed shader variant chunks. |
| [GetDynamicBatchingForPlatform](PlayerSettings.GetDynamicBatchingForPlatform.md) | Returns true if dynamic batching is enabled for the given BuildTarget. |
| [GetEditorAssembliesCompatibilityLevel](PlayerSettings.GetEditorAssembliesCompatibilityLevel.md) | Gets .NET API compatibility level for the editor assemblies. |
| [GetGraphicsAPIs](PlayerSettings.GetGraphicsAPIs.md) | Get graphics APIs to be used on a build platform. |
| [GetIcons](PlayerSettings.GetIcons.md) | Returns the list of assigned icons for the specified build target. |
| [GetIconSizes](PlayerSettings.GetIconSizes.md) | Returns a list of icon sizes for the specified platform. |
| [GetIl2CppCodeGeneration](PlayerSettings.GetIl2CppCodeGeneration.md) | Gets the value of code generation option for IL2CPP. |
| [GetIl2CppCompilerConfiguration](PlayerSettings.GetIl2CppCompilerConfiguration.md) | Gets compiler configuration used when compiling generated C++ code for the build target you specify. |
| [GetIl2CppStacktraceInformation](PlayerSettings.GetIl2CppStacktraceInformation.md) | Gets stack trace information option for il2cpp builds for the build target you specify. |
| [GetManagedStrippingLevel](PlayerSettings.GetManagedStrippingLevel.md) | Gets the managed code stripping level set for the build target you select |
| [GetMobileMTRendering](PlayerSettings.GetMobileMTRendering.md) | Check if multithreaded rendering option for mobile platform is enabled. |
| [GetNormalMapEncoding](PlayerSettings.GetNormalMapEncoding.md) | Gets the NormalMapEncoding for the build target you select. |
| [GetOverrideShaderChunkSettingsForPlatform](PlayerSettings.GetOverrideShaderChunkSettingsForPlatform.md) | If the value is true, settings for the buildTarget override the default settings. |
| [GetPlatformIcons](PlayerSettings.GetPlatformIcons.md) | Gets the list of available icon slots for the specified build target and kind. The BuildTargetGroup overload is marked for deprecation in the future; use the NamedBuildTarget overload. |
| [GetPreloadedAssets](PlayerSettings.GetPreloadedAssets.md) | Returns the assets that will be loaded at start up in the player and be kept alive until the player terminates. |
| [GetScriptingBackend](PlayerSettings.GetScriptingBackend.md) | Gets the scripting framework for the build target you select. |
| [GetScriptingDefineSymbols](PlayerSettings.GetScriptingDefineSymbols.md) | Gets the array of symbols for script compilation for the build target you select. Symbols are semicolon-separated. For example, "SYMBOL1;SYMBOL2". |
| [GetShaderChunkCountForPlatform](PlayerSettings.GetShaderChunkCountForPlatform.md) | Gets the default limit on the number of shader variant chunks Unity loads and keeps in memory for the build target. |
| [GetShaderChunkSizeInMBForPlatform](PlayerSettings.GetShaderChunkSizeInMBForPlatform.md) | Gets the default size for compressed shader variant chunks for the build target. |
| [GetShaderPrecisionModel](PlayerSettings.GetShaderPrecisionModel.md) | Gets the active shader precision model. |
| [GetStackTraceLogType](PlayerSettings.GetStackTraceLogType.md) | Gets stack trace logging options. |
| [GetStaticBatchingForPlatform](PlayerSettings.GetStaticBatchingForPlatform.md) | Returns true if static batching is enabled for the given BuildTarget. |
| [GetSupportedIconKinds](PlayerSettings.GetSupportedIconKinds.md) | Retrieves all PlatformIconKind values supported by the specified build target. |
| [GetTemplateCustomValue](PlayerSettings.GetTemplateCustomValue.md) | Returns a value of a custom template variable. |
| [GetUseDefaultGraphicsAPIs](PlayerSettings.GetUseDefaultGraphicsAPIs.md) | Is a build platform using automatic graphics API choice? |
| [GetVirtualTexturingSupportEnabled](PlayerSettings.GetVirtualTexturingSupportEnabled.md) | Is virtual texturing enabled. |
| [SetAdditionalCompilerArguments](PlayerSettings.SetAdditionalCompilerArguments.md) | Sets additional compiler arguments for a build target. |
| [SetAdditionalIl2CppArgs](PlayerSettings.SetAdditionalIl2CppArgs.md) | Set additional arguments passed to the IL2CPP compiler during the build process. |
| [SetApiCompatibilityLevel](PlayerSettings.SetApiCompatibilityLevel.md) | Sets .NET API compatibility level for specified build target. |
| [SetApplicationIdentifier](PlayerSettings.SetApplicationIdentifier.md) | Sets the application identifier for a platform. |
| [SetArchitecture](PlayerSettings.SetArchitecture.md) | Sets the target CPU architecture for the build target. |
| [SetCaptureStartupLogs](PlayerSettings.SetCaptureStartupLogs.md) | Set whether a given build target is configured to capture startuplogs |
| [SetDefaultShaderChunkCount](PlayerSettings.SetDefaultShaderChunkCount.md) | Sets the default limit on the number of shader variant chunks Unity loads and keeps in memory. |
| [SetDefaultShaderChunkSizeInMB](PlayerSettings.SetDefaultShaderChunkSizeInMB.md) | Sets the default size for compressed shader variant chunks. |
| [SetDynamicBatchingForPlatform](PlayerSettings.SetDynamicBatchingForPlatform.md) | Sets dynamic batching for the given BuildTarget. |
| [SetEditorAssembliesCompatibilityLevel](PlayerSettings.SetEditorAssembliesCompatibilityLevel.md) | Sets .NET API compatibility level for Editor Assemblies. |
| [SetGraphicsAPIs](PlayerSettings.SetGraphicsAPIs.md) | Sets the graphics APIs used on a build platform. |
| [SetIcons](PlayerSettings.SetIcons.md) | Assigns a list of icons for the specified platform. |
| [SetIl2CppCodeGeneration](PlayerSettings.SetIl2CppCodeGeneration.md) | Sets the code generation option for IL2CPP for the specified build target. |
| [SetIl2CppCompilerConfiguration](PlayerSettings.SetIl2CppCompilerConfiguration.md) | Sets compiler configuration used when compiling generated C++ code for a particular build target. |
| [SetIl2CppStacktraceInformation](PlayerSettings.SetIl2CppStacktraceInformation.md) | Sets stack trace information option for il2cpp builds for the build target you specify. |
| [SetManagedStrippingLevel](PlayerSettings.SetManagedStrippingLevel.md) | Sets the managed code stripping level for specified build target. |
| [SetMobileMTRendering](PlayerSettings.SetMobileMTRendering.md) | Enable or disable multithreaded rendering option for mobile platform. |
| [SetNormalMapEncoding](PlayerSettings.SetNormalMapEncoding.md) | Sets the normal map encoding for the given build target. |
| [SetOverrideShaderChunkSettingsForPlatform](PlayerSettings.SetOverrideShaderChunkSettingsForPlatform.md) | Enable this to override the default shader variant chunk settings. |
| [SetPlatformIcons](PlayerSettings.SetPlatformIcons.md) | Assign a list of icons for the specified build target and platform icon kind. |
| [SetPreloadedAssets](PlayerSettings.SetPreloadedAssets.md) | Assigns the assets that will be loaded at start up in the player and be kept alive until the player terminates. |
| [SetScriptingBackend](PlayerSettings.SetScriptingBackend.md) | Sets the scripting framework for a given build target. |
| [SetScriptingDefineSymbols](PlayerSettings.SetScriptingDefineSymbols.md) | Set user-specified symbols for script compilation for the given build target. |
| [SetShaderChunkCountForPlatform](PlayerSettings.SetShaderChunkCountForPlatform.md) | Sets the default limit on the number of shader variant chunks Unity loads and keeps in memory on the build target. |
| [SetShaderChunkSizeInMBForPlatform](PlayerSettings.SetShaderChunkSizeInMBForPlatform.md) | Sets the default size for compressed shader variant chunks on the build target. |
| [SetShaderPrecisionModel](PlayerSettings.SetShaderPrecisionModel.md) | Sets the shader precision model. |
| [SetStackTraceLogType](PlayerSettings.SetStackTraceLogType.md) | Set stack trace logging options. Note: calling this function will implicitly call Application.SetStackTraceLogType. |
| [SetStaticBatchingForPlatform](PlayerSettings.SetStaticBatchingForPlatform.md) | Sets static batching for the given BuildTarget. |
| [SetTemplateCustomValue](PlayerSettings.SetTemplateCustomValue.md) | Sets a value of a custom template variable. |
| [SetUseDefaultGraphicsAPIs](PlayerSettings.SetUseDefaultGraphicsAPIs.md) | Should a build platform use automatic graphics API choice. |
| [SetVirtualTexturingSupportEnabled](PlayerSettings.SetVirtualTexturingSupportEnabled.md) | Enable virtual texturing. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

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

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
