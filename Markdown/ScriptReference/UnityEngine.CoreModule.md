---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.CoreModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.CoreModule.html"
source_sha256: ea3d4f30d735232a4d9cf1593196c97ece8f0d39dea0ad514154da78d74a5ab2
---

# UnityEngine.CoreModule

## Declaration

```csharp

```

### Description

The Core module implements basic classes required for Unity to function.

This module cannot be disabled.

### Classes

| Class | Description |
| --- | --- |
| [AddComponentMenu](AddComponentMenu.md) | The AddComponentMenu attribute allows you to place a script anywhere in the "Component" menu, instead of just the "Component->Scripts" menu. |
| [AlwaysLinkAssemblyAttribute](Scripting.AlwaysLinkAssemblyAttribute.md) | Ensure an assembly is always processed during managed code stripping. |
| [AnimationCurve](AnimationCurve.md) | Represents the variation of a value over time. AnimationCurves are typically used to animate the value of Component properties in AnimationClip, but you can use them to dynamically drive any float value. |
| [Application](Application.md) | Provides access to application runtime data. |
| [Application](WSA.Application.md) | Provides essential methods related to Window Store application. |
| [Application](Device.Application.md) | Access to platform-specific application runtime data. |
| [ArchiveFileInterface](Unity.IO.Archive.ArchiveFileInterface.md) | Provides methods for managing Unity archive files. |
| [Arguments](DedicatedServer.Arguments.md) | DedicatedServer.Arguments provide accessors for common CLI options. |
| [AssemblyIsEditorAssembly](AssemblyIsEditorAssembly.md) | Assembly level attribute. Any classes in an assembly with this attribute will be considered to be Editor Classes. |
| [Assert](Assertions.Assert.md) | The Assert class contains assertion methods for setting invariants in the code. |
| [AssertionException](Assertions.AssertionException.md) | An exception that is thrown when an assertion fails. |
| [AsyncGPUReadback](Rendering.AsyncGPUReadback.md) | Allows the asynchronous read back of GPU resources. |
| [AsyncInstantiateOperation](AsyncInstantiateOperation.md) | Asynchronous instantiate operation on UnityEngine.Object type. |
| [AsyncInstantiateOperation<T0>](AsyncInstantiateOperation_1.md) | Provides a generic method to instantiate operations asynchronously on a UnityEngine.Object. |
| [AsyncOperation](AsyncOperation.md) | Class representing an asynchronous operation, which can be used as a yield instruction in a coroutine or awaited with the await operator. |
| [AsyncReadManager](Unity.IO.LowLevel.Unsafe.AsyncReadManager.md) | With the AsyncReadManager, you can perform asynchronous I/O operations through Unity's virtual file system. You can perform these operations on any thread or job. |
| [AsyncReadManagerMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetrics.md) | Manages the recording and retrieval of metrics from the AsyncReadManager. |
| [AsyncReadManagerMetricsFilters](Unity.IO.LowLevel.Unsafe.AsyncReadManagerMetricsFilters.md) | Defines a filter for selecting specific categories of data when summarizing AsyncReadManager metrics. |
| [AsyncReadManagerSummaryMetrics](Unity.IO.LowLevel.Unsafe.AsyncReadManagerSummaryMetrics.md) | A summary of the metrics collected for AsyncReadManager read operations. |
| [Awaitable](Awaitable.md) | Custom Unity type that can be awaited and used as an async return type in the C# asynchronous programming model. |
| [Awaitable<T0>](Awaitable_1.md) | Custom Unity type that can be awaited and used as an async return type in the C# asynchronous programming model. |
| [AwaitableCompletionSource](AwaitableCompletionSource.md) | Objects allowing to control completion of an Awaitable object from user code. |
| [AwaitableCompletionSource<T0>](AwaitableCompletionSource_1.md) | Objects allowing to control completion of an Awaitable object from user code. |
| [BatchRendererGroup](Rendering.BatchRendererGroup.md) | A BatchRendererGroup is an object that lets you perform customizable high performance rendering. |
| [BeforeRenderOrderAttribute](BeforeRenderOrderAttribute.md) | Use this BeforeRenderOrderAttribute when you need to specify a custom callback order for Application.onBeforeRender. |
| [Behaviour](Behaviour.md) | Behaviours are Components that can be enabled or disabled. |
| [BillboardAsset](BillboardAsset.md) | BillboardAsset describes how a billboard is rendered. |
| [BillboardRenderer](BillboardRenderer.md) | Renders a billboard from a BillboardAsset. |
| [BurstAuthorizedExternalMethodAttribute](Unity.Burst.BurstAuthorizedExternalMethodAttribute.md) | The BurstAuthorizedExternalMethod attribute lets you mark a function as being authorized for Burst to call from within a static constructor. |
| [BurstDiscardAttribute](Unity.Burst.BurstDiscardAttribute.md) | Use this attribute to exclude a method or property from being compiled to native code by the Burst compiler. |
| [Caching](Caching.md) | The Caching class lets you manage cached AssetBundles, downloaded using UnityWebRequestAssetBundle.GetAssetBundle. |
| [Camera](Camera.md) | A Camera is a device through which the player views the world. |
| [CategoryInfoAttribute](Categorization.CategoryInfoAttribute.md) | Provide a information to order and categorize at category level. |
| [CollectionPool<T0,T1>](Pool.CollectionPool_2.md) | A Collection such as List, HashSet, Dictionary etc can be pooled and reused by using a CollectionPool. |
| [ColorGamutUtility](ColorGamutUtility.md) | Utility class to query properties of a ColorGamut. |
| [ColorUsageAttribute](ColorUsageAttribute.md) | Attribute used to configure the usage of the ColorField and Color Picker for a color. |
| [ColorUtility](ColorUtility.md) | A collection of common color functions. |
| [CommandBuffer](Rendering.CommandBuffer.md) | List of graphics commands to execute. |
| [CommandBufferExtensions](Rendering.CommandBufferExtensions.md) | Static class providing extension methods for CommandBuffer. |
| [Component](Component.md) | Base class for everything that can be attached to a GameObject. |
| [ComputeBuffer](ComputeBuffer.md) | GPU data buffer, mostly for use with compute shaders. |
| [ComputeShader](ComputeShader.md) | Compute Shader asset. |
| [ContextMenu](ContextMenu.md) | Use the ContextMenu attribute to add commands to the context menu of the Inspector window. |
| [ContextMenuItemAttribute](ContextMenuItemAttribute.md) | Use this attribute to add a context menu to a field that calls a named method. |
| [Coroutine](Coroutine.md) | MonoBehaviour.StartCoroutine returns a Coroutine. Instances of this class are only used to reference these coroutines, and do not hold any exposed properties or functions. |
| [Coverage](TestTools.Coverage.md) | Describes the interface for the code coverage data exposed by mono. |
| [CrashReport](CrashReport.md) | Holds data for a single application crash event and provides access to all gathered crash reports. |
| [CrashReporting](Windows.CrashReporting.md) | Provides information specific to crash reporting on Windows platforms. |
| [CreateAssetMenuAttribute](CreateAssetMenuAttribute.md) | Mark a ScriptableObject-derived type to be automatically listed in the Assets/Create submenu, so that instances of the type can be easily created and stored in the project as ".asset" files. |
| [Crypto](Windows.Crypto.md) | Class representing cryptography algorithms. |
| [Cubemap](Cubemap.md) | Class for handling cube maps, Use this to create or modify existing cube map assets. |
| [CubemapArray](CubemapArray.md) | Class for handling Cubemap arrays. |
| [CullingGroup](CullingGroup.md) | Describes a set of bounding spheres that should have their visibility and distances maintained. |
| [Cursor](Cursor.md) | Cursor API for setting the cursor (mouse pointer). |
| [Cursor](WSA.Cursor.md) | Cursor API for Windows Store Apps. |
| [CustomRenderTexture](CustomRenderTexture.md) | Custom Render Textures are an extension to Render Textures that allow you to render directly to the Texture using a Shader. |
| [CustomRenderTextureManager](CustomRenderTextureManager.md) | Custom Render Texture Manager. |
| [CustomSampler](Profiling.CustomSampler.md) | Custom CPU Profiler label used for profiling arbitrary code blocks. |
| [CustomYieldInstruction](CustomYieldInstruction.md) | Base class for custom yield instructions to suspend coroutines. |
| [D3D12DeviceFilterLists](D3D12DeviceFilterLists.md) | Set of parameters used to define a Windows device or group of Windows devices. |
| [DataUtility](Sprites.DataUtility.md) | Helper utilities for accessing Sprite data. |
| [DeallocateOnJobCompletionAttribute](Unity.Collections.DeallocateOnJobCompletionAttribute.md) | Automatically deallocates a native container when a job is finished. |
| [Debug](Debug.md) | Class containing methods to ease debugging while developing a game. |
| [DefaultExecutionOrder](DefaultExecutionOrder.md) | Specifies the script execution order for a MonoBehaviour-derived class relative to other MonoBehaviour-derived types. |
| [DelayedAttribute](DelayedAttribute.md) | Delays the update of a variable's value. |
| [Device](tvOS.Device.md) | Interface into tvOS specific functionality. |
| [Device](iOS.Device.md) | Interface into iOS specific functionality. |
| [DictationRecognizer](Windows.Speech.DictationRecognizer.md) | DictationRecognizer listens to speech input and attempts to determine what phrase was uttered. |
| [DictionaryPool<T0,T1>](Pool.DictionaryPool_2.md) | A version of CollectionPool<T0,T1> for Dictionaries. |
| [Directory](Windows.Directory.md) | Exposes static methods for directory operations. |
| [DisallowMultipleComponent](DisallowMultipleComponent.md) | Prevents MonoBehaviour of same type (or subtype) to be added more than once to a GameObject. |
| [DiscreteTimeTimeExtensions](Unity.IntegerTime.DiscreteTimeTimeExtensions.md) | Extension methods for the DiscreteTime. |
| [Display](Display.md) | Provides access to a display or screen for rendering operations. |
| [DisposeSentinel](Unity.Collections.LowLevel.Unsafe.DisposeSentinel.md) | Contains methods that automatically detect memory leaks. |
| [DynamicGI](DynamicGI.md) | Query and control Enlighten Realtime Global Illumination. |
| [ElementInfoAttribute](Categorization.ElementInfoAttribute.md) | Provide a information to order and categorize at element level (in a category). |
| [EnumButtonsAttribute](EnumButtonsAttribute.md) | Attribute to enable editing an enum with a ToggleButtonGroup. |
| [ExcludeFromCoverageAttribute](TestTools.ExcludeFromCoverageAttribute.md) | Allows you to exclude an Assembly, Class, Constructor, Method or Struct from Coverage. |
| [ExcludeFromObjectFactoryAttribute](ExcludeFromObjectFactoryAttribute.md) | Add this attribute to a class to prevent the class and its inherited classes from being created with ObjectFactory methods. |
| [ExcludeFromPresetAttribute](ExcludeFromPresetAttribute.md) | Add this attribute to a class to prevent creating a Preset from the instances of the class. |
| [ExecuteAlways](ExecuteAlways.md) | Causes a MonoBehaviour-derived class to execute in Edit mode and prefab editing mode in addition to at runtime. |
| [ExecuteInEditMode](ExecuteInEditMode.md) | Causes a MonoBehaviour-derived class to execute in Edit mode in addition to at runtime. |
| [ExpressionEvaluator](ExpressionEvaluator.md) | Evaluates simple math expressions; supports int / float and operators: + - \* / % ^ ( ). |
| [ExternalGPUProfiler](Experimental.Rendering.ExternalGPUProfiler.md) | The ExternalGPUProfiler API allows developers to programatically take GPU frame captures in conjunction with supported external GPU profilers. GPU frame captures can be used to both analyze performance and debug graphics related issues. |
| [File](Windows.File.md) | Provides static methods for file operations. |
| [Flare](Flare.md) | A flare asset. Read more about flares in the components reference. |
| [FlareLayer](FlareLayer.md) | FlareLayer component. |
| [FloatComparer](Assertions.Comparers.FloatComparer.md) | A float comparer used by Assert performing approximate comparison. |
| [FormerlySerializedAsAttribute](Serialization.FormerlySerializedAsAttribute.md) | Use this attribute to rename a field without losing its serialized value. |
| [FrameCapture](Apple.FrameCapture.md) | Interface to control XCode Frame Capture. |
| [FrameDebugger](FrameDebugger.md) | Controls the Frame Debugger from a script. |
| [FrameTimingManager](FrameTimingManager.md) | Provides frame-level CPU and GPU time measurements. |
| [GameObject](GameObject.md) | Base class for all objects that can exist in a scene. Add components to a GameObject to control its appearance and behavior. |
| [GarbageCollector](Scripting.GarbageCollector.md) | API to control the garbage collector on the Mono and IL2CPP scripting backends. |
| [GenericPool<T0>](Pool.GenericPool_1.md) | Provides a static implementation of ObjectPool<T0>. |
| [GeometryUtility](GeometryUtility.md) | Utility class for common geometric functions. |
| [Gizmos](Gizmos.md) | Gizmos are used to give visual debugging or setup aids in the Scene view. |
| [GL](GL.md) | Low-level graphics library. |
| [Gradient](Gradient.md) | Represents a Gradient used for animating colors. |
| [GradientUsageAttribute](GradientUsageAttribute.md) | Controls how the Gradient inspector editor treats the color values. |
| [GrammarRecognizer](Windows.Speech.GrammarRecognizer.md) | The GrammarRecognizer is a complement to the KeywordRecognizer. In many cases developers will find the KeywordRecognizer fills all their development needs. However, in some cases, more complex grammars will be better expressed in the form of an xml file on disk. The GrammarRecognizer uses Extensible Markup Language (XML) elements and attributes, as specified in the World Wide Web Consortium (W3C) Speech Recognition Grammar Specification (SRGS) Version 1.0. These XML elements and attributes represent the rule structures that define the words or phrases (commands) recognized by speech recognition engines. |
| [Graphics](Graphics.md) | Raw interface to Unity's drawing functions. |
| [GraphicsBuffer](GraphicsBuffer.md) | GPU graphics data buffer, for working with geometry or compute shader data. |
| [GraphicsFormatUtility](Experimental.Rendering.GraphicsFormatUtility.md) | This utility class contains helper functions that enable you to query properties of a TextureFormat, RenderTextureFormat, or GraphicsFormat. This class also includes format conversion and size calculation functions. |
| [GraphicsSettings](Rendering.GraphicsSettings.md) | Script interface for Graphics Settings. |
| [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md) | Collection of shader variants and associated graphics states. |
| [GraphicsTexture](Rendering.GraphicsTexture.md) | Represents the view on a single texture resource that is uploaded to the graphics device. |
| [Handheld](Handheld.md) | Interface into functionality unique to handheld devices. |
| [HashSetPool<T0>](Pool.HashSetPool_1.md) | A version of CollectionPool<T0,T1> for HashSets. |
| [HashUnsafeUtilities](HashUnsafeUtilities.md) | Utilities to compute hashes with unsafe code. |
| [HashUtilities](HashUtilities.md) | Utilities to compute hashes. |
| [HDROutputSettings](HDROutputSettings.md) | Provides access to HDR display settings and information. |
| [HeaderAttribute](HeaderAttribute.md) | Use this PropertyAttribute to add a header above some fields in the Inspector. |
| [HelpURLAttribute](HelpURLAttribute.md) | Provide a custom documentation URL for a class. |
| [HideInCallstackAttribute](HideInCallstackAttribute.md) | Marks the methods you want to hide from the Console window call stack. When you hide these methods they are removed from the detail area of the selected message in the Console window. Note: The intended use for HideInCallstackAttribute is to reduce call stack clutter by hiding trivial helper methods. If you apply [HideInCallstack] to the method that actually writes to the log, although the name is hidden from the detail view, the Console window still provides a clickable link to the called method. |
| [HideInInspector](HideInInspector.md) | Flags a variable to not appear in the Inspector. |
| [IconAttribute](IconAttribute.md) | Attribute to specify an icon for a MonoBehaviour or ScriptableObject. |
| [IgnoredByDeepProfilerAttribute](Unity.Profiling.IgnoredByDeepProfilerAttribute.md) | IgnoredByDeepProfilerAttribute prevents Unity Profiler from capturing method calls. |
| [IJobExtensions](Unity.Jobs.IJobExtensions.md) | Contains extension methods for jobs implementing the IJob interface. |
| [IJobForExtensions](Unity.Jobs.IJobForExtensions.md) | Contains extension methods for jobs implementing the IJobFor interface. |
| [IJobParallelForExtensions](Unity.Jobs.IJobParallelForExtensions.md) | Contains extension methods for jobs implementing the IJobParallelFor interface. |
| [IJobParallelForTransformExtensions](Jobs.IJobParallelForTransformExtensions.md) | Contains extension methods for IJobParallelForTransform. |
| [ImageEffectAfterScale](ImageEffectAfterScale.md) | Any Image Effect with this attribute will be rendered after Dynamic Resolution stage. |
| [ImageEffectAllowedInSceneView](ImageEffectAllowedInSceneView.md) | Any Image Effect with this attribute can be rendered into the Scene view camera. |
| [ImageEffectOpaque](ImageEffectOpaque.md) | Any Image Effect with this attribute will be rendered after opaque geometry but before transparent geometry. |
| [ImageEffectTransformsToLDR](ImageEffectTransformsToLDR.md) | When using HDR rendering it can sometime be desirable to switch to LDR rendering during ImageEffect rendering. |
| [ImageEffectUsesCommandBuffer](ImageEffectUsesCommandBuffer.md) | Use this attribute when image effects are implemented using Command Buffers. |
| [Input](Windows.Input.md) | Provides static methods for Windows specific input manipulation. |
| [InspectorNameAttribute](InspectorNameAttribute.md) | Use this attribute on enum value declarations to change the display name shown in the Inspector. |
| [InspectorOrderAttribute](InspectorOrderAttribute.md) | Shows sorted enum values in the Inspector enum UI dropdowns i.e. EditorGUI.EnumPopup, PropertyField etc. This attribute can be applied to enum types only. |
| [InvalidImportException](Rendering.InvalidImportException.md) | Exception raised by the Resource Loader on SRP's. |
| [JobHandleUnsafeUtility](Unity.Jobs.LowLevel.Unsafe.JobHandleUnsafeUtility.md) | Contains unsafe utility methods for JobHandle instances. |
| [JobProducerTypeAttribute](Unity.Jobs.LowLevel.Unsafe.JobProducerTypeAttribute.md) | Indicates that a job interface's Execute method can be Burst compiled. |
| [JobsUtility](Unity.Jobs.LowLevel.Unsafe.JobsUtility.md) | Provides methods for creating, running, and debugging jobs. |
| [KeywordRecognizer](Windows.Speech.KeywordRecognizer.md) | KeywordRecognizer listens to speech input and attempts to match uttered phrases to a list of registered keywords. |
| [Launcher](WSA.Launcher.md) | Class which is capable of launching user's default app for file type or a protocol. See also PlayerSettings where you can specify file or URI associations. |
| [LensFlare](LensFlare.md) | Script interface for a Lens flare component. |
| [LicenseInformation](Windows.LicenseInformation.md) | This class provides information regarding application's trial status and allows initiating application purchase. |
| [Light](Light.md) | Script interface for light components. |
| [Light2DBase](U2D.Light2DBase.md) | Provides a base class for 2D lights. |
| [LightingSettings](LightingSettings.md) | An object containing settings for precomputing lighting data, that Unity can serialize as a Lighting Settings Asset. |
| [LightmapData](LightmapData.md) | Data of a lightmap. |
| [LightmapperUtils](Experimental.GlobalIllumination.LightmapperUtils.md) | Utility class for converting Unity Lights to light types recognized by the baking backends. |
| [Lightmapping](Experimental.GlobalIllumination.Lightmapping.md) | Interface to the light baking backends. |
| [LightmapSettings](LightmapSettings.md) | Stores lightmaps of the Scene. |
| [LightProbeGroup](LightProbeGroup.md) | Specifies where and how to bake a list of light probes. |
| [LightProbeProxyVolume](LightProbeProxyVolume.md) | The Light Probe Proxy Volume component offers the possibility to use higher resolution lighting for large non-static GameObjects. |
| [LightProbes](LightProbes.md) | Stores light probe data for all currently loaded Scenes. |
| [LineRenderer](LineRenderer.md) | The line renderer is used to draw free-floating lines in 3D space. |
| [LineUtility](LineUtility.md) | A collection of common line functions. |
| [LinkedPool<T0>](Pool.LinkedPool_1.md) | A linked list version of IObjectPool<T0>. |
| [ListPool<T0>](Pool.ListPool_1.md) | A version of CollectionPool<T0,T1> for Lists. |
| [LoadStoreActionDebugModeSettings](Rendering.LoadStoreActionDebugModeSettings.md) | Whether to show undefined areas of the display that might cause rendering problems in your built application. |
| [LODGroup](LODGroup.md) | LODGroup lets you group multiple Renderers into LOD levels. |
| [Logger](Logger.md) | Initializes a new instance of the Logger. |
| [MachineLearningContext](Rendering.MachineLearningContext.md) | Represents a machine learning context used for lifetime control and pooling of the compiled MachineLearningOperator. |
| [MachineLearningOperatorDispatcher](Rendering.MachineLearningOperatorDispatcher.md) | Static dispatcher class for executing machine learning operators. |
| [MachineLearningOperatorFactory](Rendering.MachineLearningOperatorFactory.md) | Static factory class for creating machine learning operators. |
| [MakeSerializableAttribute](MakeSerializableAttribute.md) | Register a type as Serializable. |
| [ManagedReferenceUtility](Serialization.ManagedReferenceUtility.md) | Utility functions related to SerializeReference manipulation and access. |
| [Material](Material.md) | The material class. |
| [MaterialPropertyBlock](MaterialPropertyBlock.md) | A block of material values to apply. |
| [MemoryProfiler](Unity.Profiling.Memory.MemoryProfiler.md) | The memory profiler API provides functionality for taking memory snapshots or adding metadata to them. |
| [MemorySnapshotMetadata](Unity.Profiling.Memory.MemorySnapshotMetadata.md) | Container for memory snapshot metadata. |
| [Mesh](Mesh.md) | A class that allows you to create or modify meshes. |
| [MeshFilter](MeshFilter.md) | A class to access the Mesh of the mesh filter. |
| [MeshRenderer](MeshRenderer.md) | Renders the mesh from the MeshFilter component on the same GameObject. |
| [MessageEventArgs](Networking.PlayerConnection.MessageEventArgs.md) | Arguments passed to Action callbacks registered in PlayerConnection. |
| [MinAttribute](MinAttribute.md) | Attribute used to make a float or int variable in a script be restricted to a specific minimum value. |
| [MonoBehaviour](MonoBehaviour.md) | MonoBehaviour is a base class that many Unity scripts derive from. |
| [MultilineAttribute](MultilineAttribute.md) | Attribute to make a string be edited with a multi-line textfield. |
| [NativeArrayUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeArrayUnsafeUtility.md) | Contains unsafe methods for working with NativeArray instances. |
| [NativeContainerAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerAttribute.md) | Allows you to create your own custom native container. |
| [NativeContainerIsAtomicWriteOnlyAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerIsAtomicWriteOnlyAttribute.md) | Indicates that the native container only allows writing, and can only be written to in safe, parallel contexts. |
| [NativeContainerIsReadOnlyAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerIsReadOnlyAttribute.md) | Marks a native container type as read only. |
| [NativeContainerSupportsDeallocateOnJobCompletionAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsDeallocateOnJobCompletionAttribute.md) | Indicates that a NativeContainer can be automatically deallocated when a job is complete. |
| [NativeContainerSupportsDeferredConvertListToArray](Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsDeferredConvertListToArray.md) | Indicates that the native container type can be passed to the Schedule method of an IJobParallelForDefer job. |
| [NativeContainerSupportsMinMaxWriteRestrictionAttribute](Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsMinMaxWriteRestrictionAttribute.md) | Indicates that a native container type can restrict its writable ranges to be between a min and a max index. |
| [NativeDisableContainerSafetyRestrictionAttribute](Unity.Collections.LowLevel.Unsafe.NativeDisableContainerSafetyRestrictionAttribute.md) | Explicitly disable the safety system for a NativeContainer. |
| [NativeDisableParallelForRestrictionAttribute](Unity.Collections.NativeDisableParallelForRestrictionAttribute.md) | Indicates that multiple jobs can safely access the same NativeContainer at the same time. |
| [NativeDisableUnsafePtrRestrictionAttribute](Unity.Collections.LowLevel.Unsafe.NativeDisableUnsafePtrRestrictionAttribute.md) | Enable the use of unsafe pointers in jobs. |
| [NativeFixedLengthAttribute](Unity.Collections.NativeFixedLengthAttribute.md) | Indicates that a native container has a size that will never change. |
| [NativeLeakDetection](Unity.Collections.NativeLeakDetection.md) | Contains settings for native leak detection. |
| [NativeSetClassTypeToNullOnScheduleAttribute](Unity.Collections.LowLevel.Unsafe.NativeSetClassTypeToNullOnScheduleAttribute.md) | Sets the managed reference to a class to null on a copy of the job struct that is passed to a job. |
| [NativeSetThreadIndexAttribute](Unity.Collections.LowLevel.Unsafe.NativeSetThreadIndexAttribute.md) | Inject a worker thread index into an int on the job struct. |
| [NativeSliceUnsafeUtility](Unity.Collections.LowLevel.Unsafe.NativeSliceUnsafeUtility.md) | Contains unsafe methods for working with NativeSlice instances. |
| [NonReorderableAttribute](NonReorderableAttribute.md) | Disables reordering of an array or list in the Inspector window. |
| [Notification](Playables.Notification.md) | Default implementation for Playable notifications. |
| [Object](Object.md) | Base class for all objects Unity can reference. |
| [ObjectIdRequest](Rendering.ObjectIdRequest.md) | ObjectId request that can be used to determine the object corresponding to each pixel. Can be submitted using either Camera.SubmitRenderRequest or RenderPipeline.SubmitRenderRequest, and the results can be used either on the CPU in C# or the GPU in a shader. |
| [ObjectIdResult](Rendering.ObjectIdResult.md) | The results of an ObjectIdRequest, stored in ObjectIdRequest.\_result, containing the ObjectIdResult.idToObjectMapping that is needed to interpret the color-encoded object IDs that are rendered in the ObjectIdRequest.\_destination RenderTexture. |
| [ObjectPool<T0>](Pool.ObjectPool_1.md) | A stack-based pool of object instances of type T, which implements the IObjectPool interface. |
| [OcclusionArea](OcclusionArea.md) | OcclusionArea is an area in which occlusion culling is performed. |
| [OcclusionPortal](OcclusionPortal.md) | The portal for dynamically changing occlusion at runtime. |
| [OnDemandRendering](Rendering.OnDemandRendering.md) | Use the OnDemandRendering class to control and query information about your application's rendering speed independent from all other subsystems (such as physics, input, or animation). |
| [OnDemandResources](iOS.OnDemandResources.md) | On Demand Resources API. |
| [OnDemandResourcesRequest](iOS.OnDemandResourcesRequest.md) | Represents a request for On Demand Resources (ODR). It's an AsyncOperation and can be yielded in a coroutine. |
| [PhotoCapture](Windows.WebCam.PhotoCapture.md) | Captures a photo from the web camera and stores it in memory or on disk. |
| [PhotoCaptureFrame](Windows.WebCam.PhotoCaptureFrame.md) | Contains information captured from the web camera. |
| [PhraseRecognitionSystem](Windows.Speech.PhraseRecognitionSystem.md) | Phrase recognition system is responsible for managing phrase recognizers and dispatching recognition events to them. |
| [PhraseRecognizer](Windows.Speech.PhraseRecognizer.md) | A common base class for both keyword recognizer and grammar recognizer. |
| [Ping](Ping.md) | Ping any given IP address (given in dot notation). |
| [PIX](Rendering.PIX.md) | Provides an interface to control GPU frame capture in Microsoft's PIX software. |
| [PixelPerfectRendering](U2D.PixelPerfectRendering.md) | A collection of APIs that facilitate pixel perfect rendering of sprite-based renderers. |
| [PlayableAsset](Playables.PlayableAsset.md) | A base class for assets that can be used to instantiate a Playable at runtime. |
| [PlayableBehaviour](Playables.PlayableBehaviour.md) | PlayableBehaviour is the base class from which every custom playable script derives. |
| [PlayableExtensions](Playables.PlayableExtensions.md) | Extensions for all the types that implements IPlayable. |
| [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md) | Extensions for all the types that implements IPlayableOutput. |
| [PlayerConnection](Networking.PlayerConnection.PlayerConnection.md) | Used for handling the network connection from the Player to the Editor. |
| [PlayerLoop](LowLevel.PlayerLoop.md) | Provides static methods for retrieving and modifying the Unity Player loop. |
| [PlayerPrefs](PlayerPrefs.md) | PlayerPrefs is a class that stores Player preferences between game sessions. It can store string, float and integer values into the user's platform registry. |
| [PlayerPrefsException](PlayerPrefsException.md) | Exceptions thrown by PlayerPrefs when it can't store a preference value. |
| [PreferBinarySerialization](PreferBinarySerialization.md) | Prefer ScriptableObject derived type to use binary serialization regardless of project's asset serialization mode. |
| [PreserveAttribute](Scripting.PreserveAttribute.md) | PreserveAttribute prevents byte code stripping from removing a class, method, field, or property. |
| [Profiler](Profiling.Profiler.md) | Controls the Profiler from script. |
| [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md) | Utility class which provides access to low level Profiler API. |
| [Projector](Projector.md) | A script interface for a projector component. |
| [PropertyAttribute](PropertyAttribute.md) | Base class to derive custom property attributes from. Use this to create custom attributes for script variables. |
| [QualitySettings](QualitySettings.md) | This represents the script interface for Quality Settings. |
| [Random](Random.md) | Easily generate random data for games. |
| [RangeAttribute](RangeAttribute.md) | Attribute used to make a float or int variable in a script be restricted to a specific range. |
| [RationalTimeExtensions](Unity.IntegerTime.RationalTimeExtensions.md) | Extension method operations for RationalTime. |
| [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) | Spatial data structure optimized for efficient ray tracing on the GPU. |
| [RayTracingShader](Rendering.RayTracingShader.md) | A shader for GPU ray tracing. |
| [ReadOnlyAttribute](Unity.Collections.ReadOnlyAttribute.md) | Marks a member of a struct used in a job as read-only. |
| [Recorder](Profiling.Recorder.md) | Records profiling data produced by a specific Sampler. |
| [RecreatePipelineOnChangeAttribute](Rendering.RecreatePipelineOnChangeAttribute.md) | This attribute is used on field of a IRenderPipelineGraphicsSettings to ensure pipeline would be recreated if the value is changed. |
| [RectOffset](RectOffset.md) | Offsets for rectangles, borders, etc. |
| [RectTransform](RectTransform.md) | Position, size, anchor and pivot information for a rectangle. |
| [ReflectionProbe](ReflectionProbe.md) | The reflection probe is used to capture the surroundings into a texture which is passed to the shaders and used for reflections. |
| [Remote](tvOS.Remote.md) | A class for Apple TV remote input configuration. |
| [Renderer](Renderer.md) | General functionality for all renderers. |
| [RendererExtensions](RendererExtensions.md) | Extension methods to the Renderer class, used only for the UpdateGIMaterials method used by the Global Illumination System. |
| [RenderPipeline](Rendering.RenderPipeline.md) | Provides a way to implement rendering logic for a Scriptable Render Pipeline. |
| [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) | An asset that produces a specific IRenderPipeline. |
| [RenderPipelineAsset<T0>](Rendering.RenderPipelineAsset_1.md) | An asset that produces a specific IRenderPipeline. |
| [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) | A ScriptableObject to associate with a RenderPipeline and store project-wide settings for that Pipeline. |
| [RenderPipelineGraphicsSettingsCollection](Rendering.RenderPipelineGraphicsSettingsCollection.md) | Container class for a list of IRenderPipelineGraphicsSettings objects. |
| [RenderPipelineGraphicsSettingsExtensions](Rendering.RenderPipelineGraphicsSettingsExtensions.md) | Class that contains extensions for |
| [RenderPipelineManager](Rendering.RenderPipelineManager.md) | Static class that manages the currently active Render Pipeline. |
| [RenderSettings](Experimental.RenderSettings.md) | Experimental render settings features. |
| [RenderSettings](RenderSettings.md) | The Render Settings contain values for a range of visual elements in your Scene, like fog and ambient light. |
| [RenderSettings](Experimental.GlobalIllumination.RenderSettings.md) | Render settings related to Global Illumination. |
| [RenderTexture](RenderTexture.md) | Render textures are textures that can be rendered to. |
| [RequireAttributeUsagesAttribute](Scripting.RequireAttributeUsagesAttribute.md) | Only allowed on attribute types. If the attribute type is marked, then so too will all CustomAttributes of that type. |
| [RequireComponent](RequireComponent.md) | The RequireComponent attribute automatically adds required components as dependencies. |
| [RequireDerivedAttribute](Scripting.RequireDerivedAttribute.md) | When the type is marked, all types derived from that type will also be marked. |
| [RequiredInterfaceAttribute](Scripting.RequiredInterfaceAttribute.md) | When a type is marked, all interface implementations of the specified types will be marked. |
| [RequiredMemberAttribute](Scripting.RequiredMemberAttribute.md) | When a type is marked, all of its members with [RequiredMember] are marked. |
| [RequireImplementorsAttribute](Scripting.RequireImplementorsAttribute.md) | When the interface type is marked, all types implementing that interface will be marked. |
| [ResourceFormattedPathsAttribute](Rendering.ResourceFormattedPathsAttribute.md) | Attribute specifying information about the paths where these resources are located. |
| [ResourcePathAttribute](Rendering.ResourcePathAttribute.md) | This attribute is used to describe what path to the asset should be used. |
| [ResourcePathsAttribute](Rendering.ResourcePathsAttribute.md) | Attribute specifying information about the paths where these resources are located. |
| [ResourcePathsBaseAttribute](Rendering.ResourcePathsBaseAttribute.md) | This abstract attribute is used to describe what path to the asset should be used. |
| [ResourceRequest](ResourceRequest.md) | Asynchronous load request from the Resources bundle. |
| [Resources](Resources.md) | The Resources class allows you to find and access objects including assets. |
| [ResourcesAPI](ResourcesAPI.md) | Derive from this base class to provide alternative implementations to the C# behavior of specific Resources methods. |
| [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute.md) | Use this attribute to get a callback when the runtime is starting up and loading the first scene. |
| [Sampler](Profiling.Sampler.md) | Provides control over a CPU Profiler label. |
| [ScalableBufferManager](ScalableBufferManager.md) | Scales render textures to support dynamic resolution if the target platform/graphics API supports it. |
| [SceneManager](SceneManagement.SceneManager.md) | Manage scenes in the Player and in Play mode in the Editor. |
| [SceneManagerAPI](SceneManagement.SceneManagerAPI.md) | Provides a mechanism to override specific SceneManager methods. |
| [SceneUtility](SceneManagement.SceneUtility.md) | Scene and Build Settings related utilities. |
| [Screen](Screen.md) | Provides access to display information. |
| [Screen](Device.Screen.md) | Access platform-specific display information. |
| [ScriptableObject](ScriptableObject.md) | A class you can derive from if you want to create objects that live independently of GameObjects. |
| [ScriptableRuntimeReflectionSystem](Experimental.Rendering.ScriptableRuntimeReflectionSystem.md) | Empty implementation of IScriptableRuntimeReflectionSystem. |
| [ScriptableRuntimeReflectionSystemSettings](Experimental.Rendering.ScriptableRuntimeReflectionSystemSettings.md) | Global settings for the scriptable runtime reflection system. |
| [ScriptPlayableBinding](Playables.ScriptPlayableBinding.md) | A PlayableBinding that contains information representing a ScriptingPlayableOutput. |
| [SearchContextAttribute](Search.SearchContextAttribute.md) | This attribute can be attached to a component object field in order to have the ObjectField use the advanced Object Picker. |
| [SelectionBaseAttribute](SelectionBaseAttribute.md) | Add this attribute to a script class to mark its GameObject as a selection base object for Scene View picking. |
| [SerializeField](SerializeField.md) | Force Unity to serialize a private field. |
| [SerializeReference](SerializeReference.md) | Marks a field to be serialized as a reference instead of as a value. |
| [Shader](Shader.md) | Shader scripts used for all rendering. |
| [ShaderVariantCollection](ShaderVariantCollection.md) | ShaderVariantCollection records which shader variants are actually used in each shader. |
| [ShaderWarmup](Experimental.Rendering.ShaderWarmup.md) | Prewarms shaders in a way that is supported by all graphics APIs. |
| [ShadingRateImage](Rendering.ShadingRateImage.md) | Encapsulate the informations and capabilities related to variable rate shading images. |
| [ShadingRateInfo](Rendering.ShadingRateInfo.md) | Encapsulate the informations and capabilities related to variable rate shading.Additional resources: Variable Rate Shading. |
| [SkinnedMeshRenderer](SkinnedMeshRenderer.md) | The Skinned Mesh filter. |
| [Skybox](Skybox.md) | A script interface for the skybox component. |
| [SleepTimeout](SleepTimeout.md) | Constants for special values of Screen.sleepTimeout. |
| [Snapping](Snapping.md) | Snap values to rounded increments. |
| [SortingGroup](Rendering.SortingGroup.md) | Adding a SortingGroup component to a GameObject will ensure that all Renderers within the GameObject's descendants will be sorted and rendered together. |
| [SpaceAttribute](SpaceAttribute.md) | Use this PropertyAttribute to add some spacing in the Inspector. |
| [SparseTexture](SparseTexture.md) | Class for handling Sparse Textures. |
| [SplashScreen](Rendering.SplashScreen.md) | Provides an interface to the Unity splash screen. |
| [Sprite](Sprite.md) | Represents a Sprite object for use in 2D gameplay. |
| [SpriteAtlas](U2D.SpriteAtlas.md) | Sprite Atlas is an asset created within Unity. It is part of the built-in sprite packing solution. |
| [SpriteAtlasManager](U2D.SpriteAtlasManager.md) | Manages SpriteAtlas during runtime. |
| [SpriteDataAccessExtensions](U2D.SpriteDataAccessExtensions.md) | A list of methods designed for reading and writing to the rich internal data of a Sprite. |
| [SpriteRenderer](SpriteRenderer.md) | A component that renders a Sprite.If a GameObject has a SpriteRenderer component, the component renders the assigned Sprite asset on the screen using the position, rotation and scale from the Transform component.You can use this to draw characters, items, backgrounds, and other visual elements in a 2D game. |
| [SpriteRendererDataAccessExtensions](U2D.SpriteRendererDataAccessExtensions.md) | A list of methods that allow the caller to override what the SpriteRenderer renders. |
| [StaticBatchingUtility](StaticBatchingUtility.md) | StaticBatchingUtility can prepare your objects to take advantage of Unity's static batching. |
| [SupportedOnRenderPipelineAttribute](Rendering.SupportedOnRenderPipelineAttribute.md) | Set which render pipelines make a class active. |
| [SupportedRenderingFeatures](Rendering.SupportedRenderingFeatures.md) | Describes the rendering features supported by a given render pipeline. |
| [SystemInfo](SystemInfo.md) | Access system and hardware information. |
| [SystemInfo](Device.SystemInfo.md) | Access platform-specific system and hardware information. |
| [TextAreaAttribute](TextAreaAttribute.md) | Attribute to make a string be edited with a height-flexible and scrollable text area. |
| [TextAsset](TextAsset.md) | Represents a raw text or binary file asset. |
| [Texture](Texture.md) | Base class for Texture handling. |
| [Texture2D](Texture2D.md) | Class that represents textures in C# code. |
| [Texture2DArray](Texture2DArray.md) | Class for handling 2D texture arrays. |
| [Texture3D](Texture3D.md) | Class for handling 3D Textures, Use this to create 3D texture assets. |
| [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md) | Script interface for texture mipmap limit groups. |
| [TexturePlayableBinding](Experimental.Playables.TexturePlayableBinding.md) | A PlayableBinding that contains information representing a TexturePlayableOutput. |
| [Tile](WSA.Tile.md) | Represents tile on Windows start screen |
| [Time](Time.md) | Provides an interface to get time information from Unity. |
| [Toast](WSA.Toast.md) | Represents a toast notification in Windows Store Apps. |
| [TooltipAttribute](TooltipAttribute.md) | Specify a tooltip for a field in the Inspector window. |
| [TouchScreenKeyboard](TouchScreenKeyboard.md) | Interface for on-screen keyboards. Only native iPhone, Android, and Windows Store Apps are supported. |
| [TrailRenderer](TrailRenderer.md) | Creates a visual trail of polygons that follows a GameObject's movement, useful for emphasizing motion or creating dynamic visual effects. |
| [Transform](Transform.md) | Position, rotation and scale of an object. |
| [UnityAPICompatibilityVersionAttribute](UnityAPICompatibilityVersionAttribute.md) | Declares an assembly to be compatible (API wise) with a specific Unity API. Used by internal tools to avoid processing the assembly in order to decide whether assemblies may be using old Unity API. |
| [UnityEvent](Events.UnityEvent.md) | A zero-argument event callback that persists with the Scene and allows the registration of runtime and persistent listeners. |
| [UnityEvent<T0,T1,T2,T3>](Events.UnityEvent_4.md) | Four argument version of UnityEvent. |
| [UnityEvent<T0,T1,T2>](Events.UnityEvent_3.md) | Three argument version of UnityEvent. |
| [UnityEvent<T0,T1>](Events.UnityEvent_2.md) | Two argument version of UnityEvent. |
| [UnityEvent<T0>](Events.UnityEvent_1.md) | One argument version of UnityEvent. |
| [UnityEventBase](Events.UnityEventBase.md) | Abstract base class for UnityEvents. |
| [UnsafeGenericPool<T0>](Pool.UnsafeGenericPool_1.md) | Provides a static implementation of ObjectPool<T0>. |
| [UnsafeUtility](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.md) | Provides a collection of low-level, unsafe utility methods for memory operations in Unity. |
| [Utils](Diagnostics.Utils.md) | A utility class that you can use for diagnostic purposes. |
| [VideoCapture](Windows.WebCam.VideoCapture.md) | Records a video from the web camera directly to disk. |
| [VirtualFileSystem](Unity.IO.LowLevel.Unsafe.VirtualFileSystem.md) | Class that provides access to some of the Unity low level virtual file system APIs. |
| [VulkanDeviceFilterLists](VulkanDeviceFilterLists.md) | Set of parameters used to define an Android device or group of Android devices. |
| [WaitForEndOfFrame](WaitForEndOfFrame.md) | Suspends a coroutine until the end of the frame after Unity has rendered every Camera and GUI, just before displaying the frame on screen. |
| [WaitForFixedUpdate](WaitForFixedUpdate.md) | Suspends coroutine execution until the next fixed update. |
| [WaitForSeconds](WaitForSeconds.md) | Suspends the coroutine execution for the specified scaled time in seconds. |
| [WaitForSecondsRealtime](WaitForSecondsRealtime.md) | Suspends the coroutine execution for the specified real (unscaled) time in seconds. |
| [WaitUntil](WaitUntil.md) | Suspends the coroutine execution until the supplied delegate evaluates to true. |
| [WaitWhile](WaitWhile.md) | Suspends the coroutine execution until the supplied delegate evaluates to false. |
| [Watermark](Rendering.Watermark.md) | Provides an interface to the system that draws the Unity trial version and development build watermarks in screen space. |
| [WebCam](Windows.WebCam.WebCam.md) | Contains general information about the current state of the web camera. |
| [WriteAccessRequiredAttribute](Unity.Collections.LowLevel.Unsafe.WriteAccessRequiredAttribute.md) | Specify which struct method and property requires write access to be invoked. |
| [WriteOnlyAttribute](Unity.Collections.WriteOnlyAttribute.md) | Marks a member of a struct used in a job as write-only. |
| [YieldInstruction](YieldInstruction.md) | Base class for all yield instructions. |

### Structs

| Struct | Description |
| --- | --- |
| [ApplicationMemoryUsageChange](ApplicationMemoryUsageChange.md) | Contains information about a change in the application's memory usage. |
| [ArchiveFileInfo](Unity.IO.Archive.ArchiveFileInfo.md) | Represents information about a file included in an archive. |
| [ArchiveHandle](Unity.IO.Archive.ArchiveHandle.md) | Represents an asynchronous operation handle that references an archive. |
| [AsyncGPUReadbackRequest](Rendering.AsyncGPUReadbackRequest.md) | Represents an asynchronous request for a GPU resource. |
| [AsyncReadManagerRequestMetric](Unity.IO.LowLevel.Unsafe.AsyncReadManagerRequestMetric.md) | Metrics for an individual read request. |
| [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md) | Coordinate safe access to native container memory inside the job system. |
| [AttachmentDescriptor](Rendering.AttachmentDescriptor.md) | A declaration of a single color or depth rendering surface to be attached into a RenderPass. |
| [AttachmentIndexArray](Rendering.AttachmentIndexArray.md) | Struct encapsulating a fixed list of attachment indices used when declaring native render passes. |
| [BatchCullingContext](Rendering.BatchCullingContext.md) | Culling context for a batch. |
| [BatchCullingOutput](Rendering.BatchCullingOutput.md) | Contains the output data where OnPerformCulling will write draw commands into. |
| [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md) | Draw commands generated by the culling request. |
| [BatchDrawCommand](Rendering.BatchDrawCommand.md) | The Rendering.BatchDrawCommand struct defines instructions for drawing multiple objects in a single instanced draw call. It specifies parameters like meshes, materials, transforms, and shader properties for rendering. |
| [BatchDrawCommandIndirect](Rendering.BatchDrawCommandIndirect.md) | Represents an indirect draw command for a BatchRendererGroup. |
| [BatchDrawCommandProcedural](Rendering.BatchDrawCommandProcedural.md) | Represents a procedural draw command for a BatchRendererGroup. |
| [BatchDrawCommandProceduralIndirect](Rendering.BatchDrawCommandProceduralIndirect.md) | Represents a procedural indirect draw command for a BatchRendererGroup. |
| [BatchDrawRange](Rendering.BatchDrawRange.md) | Specifies a draw range of draw commands. |
| [BatchFilterSettings](Rendering.BatchFilterSettings.md) | Represents settings that Unity applies to draw commands in this draw range. |
| [BatchID](Rendering.BatchID.md) | The batch ID. |
| [BatchMaterialID](Rendering.BatchMaterialID.md) | The batch Material ID. |
| [BatchMeshID](Rendering.BatchMeshID.md) | The batch mesh ID. |
| [BatchPackedCullingViewID](Rendering.BatchPackedCullingViewID.md) | The ID of the view from which Unity invoked the culling. |
| [BatchQueryJob<T0,T1>](Unity.Jobs.LowLevel.Unsafe.BatchQueryJob_2.md) | Provides an implementation for batch query jobs. |
| [BatchQueryJobStruct<T0>](Unity.Jobs.LowLevel.Unsafe.BatchQueryJobStruct_1.md) | Provides an implementation for batch query jobs. |
| [BatchRendererGroupCreateInfo](Rendering.BatchRendererGroupCreateInfo.md) | Struct is used to initialize BatchRendererGroup. |
| [BlendShapeBufferRange](BlendShapeBufferRange.md) | Describes the location of blend shape vertex data in a GraphicsBuffer. |
| [BlendState](Rendering.BlendState.md) | Values for the blend state. |
| [BoneWeight](BoneWeight.md) | Describes 4 skinning bone weights that affect a vertex in a mesh. |
| [BoneWeight1](BoneWeight1.md) | Describes a bone weight that affects a vertex in a mesh. |
| [BoundingSphere](BoundingSphere.md) | Describes a single bounding sphere for use by a CullingGroup. |
| [Bounds](Bounds.md) | Represents an axis aligned bounding box. |
| [BoundsInt](BoundsInt.md) | Represents an axis aligned bounding box with all values as integers. |
| [BuildCompression](BuildCompression.md) | Contains information about compression methods, compression levels and block sizes that are supported by Asset Bundle compression at build time and recompression at runtime. |
| [Cache](Cache.md) | Data structure for cache. For more information, see Caching.AddCache. |
| [CachedAssetBundle](CachedAssetBundle.md) | Data structure for downloading AssetBundles to a customized cache path. Additional resources:UnityWebRequestAssetBundle.GetAssetBundle for more information. |
| [CameraParameters](Windows.WebCam.CameraParameters.md) | When calling PhotoCapture.StartPhotoModeAsync, you must pass in a CameraParameters object that contains the various settings that the web camera will use. |
| [CameraPlayable](Experimental.Playables.CameraPlayable.md) | An implementation of IPlayable that produces a Camera texture. |
| [CameraProperties](Rendering.CameraProperties.md) | Camera related properties in CullingParameters. |
| [Color](Color.md) | Representation of RGBA colors. |
| [Color32](Color32.md) | Representation of RGBA colors in 32 bit format. |
| [CombineInstance](CombineInstance.md) | A struct that describes a single mesh to be merged with other instances into a combined mesh. |
| [ContentNamespace](Unity.Content.ContentNamespace.md) | Provides functionality for grouping loaded Archive files into separate namespaces. |
| [Cookie](Experimental.GlobalIllumination.Cookie.md) | A helper structure used to initialize a LightDataGI structure with cookie information. |
| [CoveredMethodStats](TestTools.CoveredMethodStats.md) | Describes the summary of the code coverage for the specified method used by Coverage. For an example of typical usage, see Coverage.GetStatsFor. |
| [CoveredSequencePoint](TestTools.CoveredSequencePoint.md) | Describes a covered sequence point used by Coverage. For an example of typical usage, see Coverage.GetSequencePointsFor. |
| [CreateSceneParameters](SceneManagement.CreateSceneParameters.md) | This struct collects all the CreateScene parameters in to a single place. |
| [CullingGroupEvent](CullingGroupEvent.md) | Provides information about the current and previous states of one sphere in a CullingGroup. |
| [CullingResults](Rendering.CullingResults.md) | A struct containing the results of a culling operation. |
| [CullingSplit](Rendering.CullingSplit.md) | This struct contains the properties of a culling split. |
| [CustomRenderTextureUpdateZone](CustomRenderTextureUpdateZone.md) | Structure describing an Update Zone. |
| [D3D12DeviceFilterData](D3D12DeviceFilterData.md) | Set of parameters used to define a Windows device or group of Windows devices. |
| [D3D12GraphicsJobsDeviceFilterData](D3D12GraphicsJobsDeviceFilterData.md) | Set of parameters used to define Windows device criteria for selecting specified Graphics Jobs modes. |
| [DebugScreenCapture](Unity.Profiling.DebugScreenCapture.md) | A raw data representation of a screenshot. |
| [DepthState](Rendering.DepthState.md) | Values for the depth state. |
| [DirectionalLight](Experimental.GlobalIllumination.DirectionalLight.md) | A helper structure used to initialize a LightDataGI structure as a directional light. |
| [DiscLight](Experimental.GlobalIllumination.DiscLight.md) | A helper structure used to initialize a LightDataGI structure as a disc light. |
| [DiscreteTime](Unity.IntegerTime.DiscreteTime.md) | Data-type representing a discrete time value. |
| [DisplayInfo](DisplayInfo.md) | Represents a connected display. |
| [DrawingSettings](Rendering.DrawingSettings.md) | Settings for ScriptableRenderContext.DrawRenderers. |
| [DrivenRectTransformTracker](DrivenRectTransformTracker.md) | A component can be designed to drive a RectTransform. The DrivenRectTransformTracker struct is used to specify which RectTransforms it is driving. |
| [EarlyUpdate](PlayerLoop.EarlyUpdate.md) | Update phase in the native player loop. |
| [EntityId](EntityId.md) | A unique identifier for a Unity object. |
| [ExposedPropertyResolver](ExposedPropertyResolver.md) | Object that is used to resolve references to an ExposedReference field. |
| [ExposedReference<T0>](ExposedReference_1.md) | Creates a type whos value is resolvable at runtime. |
| [FileHandle](Unity.IO.LowLevel.Unsafe.FileHandle.md) | A handle to an asynchronously opened file. |
| [FileInfoResult](Unity.IO.LowLevel.Unsafe.FileInfoResult.md) | The results of an asynchronous AsyncReadManager.GetFileInfo call. |
| [FilteringSettings](Rendering.FilteringSettings.md) | A struct that represents filtering settings for ScriptableRenderContext.DrawRenderers. |
| [FixedUpdate](PlayerLoop.FixedUpdate.md) | Update phase in the native player loop. |
| [FrameData](Playables.FrameData.md) | This structure contains the frame information a Playable receives in Playable.PrepareFrame. |
| [FrameTiming](FrameTiming.md) | Struct containing high level CPU and GPU frame timings and accompanying relevant data. |
| [FrustumPlanes](FrustumPlanes.md) | This struct contains the view space coordinates of the near projection plane. |
| [GlobalKeyword](Rendering.GlobalKeyword.md) | Represents a global shader keyword. |
| [GradientAlphaKey](GradientAlphaKey.md) | Alpha key used by Gradient. |
| [GradientColorKey](GradientColorKey.md) | Color key used by Gradient. |
| [GraphicsBufferHandle](GraphicsBufferHandle.md) | Stores the internal handle of a GraphicsBuffer using a plain integer value. |
| [GraphicsFence](Rendering.GraphicsFence.md) | Used to manage synchronisation between tasks on async compute queues and the graphics queue. |
| [GraphicsTextureDescriptor](Rendering.GraphicsTextureDescriptor.md) | Contains all the information Unity uses to create a GraphicsTexture. |
| [Hash128](Hash128.md) | Represents a 128-bit hash value. |
| [Initialization](PlayerLoop.Initialization.md) | Update phase in the native player loop. |
| [InstantiateParameters](InstantiateParameters.md) | Parameters for Object.Instantiate and Object.InstantiateAsync. |
| [JobHandle](Unity.Jobs.JobHandle.md) | Represents a handle to a job, which uniquely identifies a job scheduled in the job system. |
| [JobRanges](Unity.Jobs.LowLevel.Unsafe.JobRanges.md) | Provides information about a range that a job is allowed to work on. |
| [Keyframe](Keyframe.md) | A keyframe that can be injected into an AnimationCurve. |
| [LayerMask](LayerMask.md) | Specifies Layers to use in a Physics.Raycast. |
| [LazyLoadReference<T0>](LazyLoadReference_1.md) | Serializable lazy reference to a UnityEngine.Object contained in an asset file. |
| [LightBakingOutput](LightBakingOutput.md) | Struct describing the result of a Global Illumination bake for a given light. |
| [LightDataGI](Experimental.GlobalIllumination.LightDataGI.md) | The interop structure to pass light information to the light baking backends. There are helper structures for Directional, Point, Spot and Rectangle lights to correctly initialize this structure. |
| [LightProbesQuery](LightProbesQuery.md) | Thread-safe struct for batch sampling Light Probes in a Scene. |
| [LightShadowCasterCullingInfo](Rendering.LightShadowCasterCullingInfo.md) | This structure contains the information to perform shadow caster culling for a given light. |
| [LinearColor](Experimental.GlobalIllumination.LinearColor.md) | Contains normalized linear color values for red, green, blue in the range of 0 to 1, and an additional intensity value. |
| [LoadSceneParameters](SceneManagement.LoadSceneParameters.md) | This struct collects all the LoadScene parameters in to a single place. |
| [LocalKeyword](Rendering.LocalKeyword.md) | Represents a shader keyword declared in a shader source file. |
| [LocalKeywordSpace](Rendering.LocalKeywordSpace.md) | Represents the local keyword space of a Shader, ComputeShader or RayTracingShader. |
| [LOD](LOD.md) | A structure that you can pass to LODGroup.SetLODs to configure a particular LOD level on a LODGroup. |
| [LODParameters](Rendering.LODParameters.md) | LODGroup culling parameters. |
| [MachineLearningOperator](Rendering.MachineLearningOperator.md) | Represents a compiled machine learning operator handle. |
| [MachineLearningTensorDescriptor](Rendering.MachineLearningTensorDescriptor.md) | This struct contains all the information required to describe an input or output tensor for a machine learning operator. |
| [MachineLearningTensorShape](Rendering.MachineLearningTensorShape.md) | Represents the shape of a tensor. |
| [MaterialEffectPlayable](Experimental.Playables.MaterialEffectPlayable.md) | An implementation of IPlayable that allows application of a Material shader to one or many texture inputs to produce a texture output. |
| [Mathf](Mathf.md) | A collection of common math functions. |
| [Matrix4x4](Matrix4x4.md) | A standard 4x4 transformation matrix. |
| [MemoryLabel](Unity.Collections.MemoryLabel.md) | Represents a memory label used for profiling and tracking memory allocations in Unity. |
| [MeshLodRange](MeshLodRange.md) | Index range (start index and index count) describing a single Mesh LOD within a Mesh.The index range is relative to the sub-mesh holding the LOD. Add SubMeshDescriptor.indexStart to this range to calculate the absolute position of the LOD within the whole index buffer.Additional resources: Mesh.SetLod, Mesh.SetLods. |
| [MetadataValue](Rendering.MetadataValue.md) | Contains a single metadata value for a batch. |
| [MipmapLimitDescriptor](MipmapLimitDescriptor.md) | Determines whether a texture uses a mipmap limit, and which mipmap limit the texture uses, when you create the texture using a constructor. |
| [NativeArray<T0>](Unity.Collections.NativeArray_1.md) | Provides a buffer of native memory to managed code, making it possible to share data between managed and native code without marshalling costs. |
| [NativeSlice<T0>](Unity.Collections.NativeSlice_1.md) | Provides a view on a buffer of native memory most commonly acquired from a NativeArray<T0>. |
| [PassIdentifier](Rendering.PassIdentifier.md) | Represents an identifier of a specific Pass in a Shader. |
| [PhraseRecognizedEventArgs](Windows.Speech.PhraseRecognizedEventArgs.md) | Provides information about a phrase recognized event. |
| [Plane](Plane.md) | Representation of a plane in 3D space. |
| [PlatformKeywordSet](Rendering.PlatformKeywordSet.md) | A collection of ShaderKeyword that represents a specific platform variant. |
| [Playable](Playables.Playable.md) | Playables are customizable runtime objects that can be connected together and are contained in a PlayableGraph to create complex behaviours. |
| [PlayableBinding](Playables.PlayableBinding.md) | Struct that holds information regarding an output of a PlayableAsset. |
| [PlayableGraph](Playables.PlayableGraph.md) | Use the PlayableGraph to manage Playable creations and destructions. |
| [PlayableOutput](Playables.PlayableOutput.md) | See: IPlayableOutput. |
| [PlayerLoopSystem](LowLevel.PlayerLoopSystem.md) | The representation of a single system that updates as part of the Player loop in Unity. |
| [PointLight](Experimental.GlobalIllumination.PointLight.md) | A helper structure used to initialize a LightDataGI structure as a point light. |
| [PooledObject<T0>](Pool.PooledObject_1.md) | A pooled object wraps a reference to an instance returned to the pool when the pooled object is disposed of. |
| [Pose](Pose.md) | Representation of a Position, and a Rotation in 3D Space |
| [PostLateUpdate](PlayerLoop.PostLateUpdate.md) | Update phase in the native player loop. |
| [PreLateUpdate](PlayerLoop.PreLateUpdate.md) | Update phase in the native player loop. |
| [PreUpdate](PlayerLoop.PreUpdate.md) | Update phase in the native player loop. |
| [ProfilerCategory](Unity.Profiling.ProfilerCategory.md) | Use to specify category for instrumentation Profiler markers. |
| [ProfilerCategoryDescription](Unity.Profiling.LowLevel.Unsafe.ProfilerCategoryDescription.md) | Provides information about Profiler category. |
| [ProfilerMarker](Unity.Profiling.ProfilerMarker.md) | Performance marker used for profiling arbitrary code blocks. |
| [ProfilerMarkerData](Unity.Profiling.LowLevel.Unsafe.ProfilerMarkerData.md) | Describes Profiler metadata parameter that can be associated with a sample. |
| [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md) | Records the Profiler metric data that a Profiler marker or counter produces. |
| [ProfilerRecorderDescription](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.md) | Gets the description of a Profiler metric. |
| [ProfilerRecorderHandle](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderHandle.md) | Gets the handle of a Profiler metric. |
| [ProfilerRecorderSample](Unity.Profiling.ProfilerRecorderSample.md) | ProfilerRecorder sample data structure. |
| [PropertyName](PropertyName.md) | Represents a string as an int for efficient lookup and comparison. Use this for common PropertyNames.Internally stores just an int to represent the string. A PropertyName can be created from a string but can not be converted back to a string. The same string always results in the same int representing that string. Thus this is a very efficient string representation in both memory and speed when all you need is comparison.PropertyName is serializable.ToString() is only implemented for debugging purposes in the editor it returns "theName:3737" in the player it returns "Unknown:3737". |
| [Quaternion](Quaternion.md) | Quaternions are used to represent rotations. |
| [RangeInt](RangeInt.md) | Describes an integer range. |
| [RasterState](Rendering.RasterState.md) | Values for the raster state. |
| [RationalTime](Unity.IntegerTime.RationalTime.md) | Data type that represents time as an integer count of a rational number. |
| [Ray](Ray.md) | Representation of rays. |
| [Ray2D](Ray2D.md) | A ray in 2D space. |
| [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md) | The parameters you use to add an instance of ray tracing axis-aligned bounding boxes (AABBs) to a RayTracingAccelerationStructure. |
| [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md) | Parameters you can use to configure ray tracing triangle geometry instances that are part of a RayTracingAccelerationStructure. |
| [RayTracingInstanceCullingConfig](Rendering.RayTracingInstanceCullingConfig.md) | Parameters for culling and filtering ray tracing instances in RayTracingAccelerationStructure.CullInstances. |
| [RayTracingInstanceCullingMaterialTest](Rendering.RayTracingInstanceCullingMaterialTest.md) | This structure is used by RayTracingAccelerationStructure.CullInstances function to avoid adding Renderers to the acceleration structure or to ignore individual sub-meshes in a Mesh based on Shaders used by Materials when building the acceleration structure. |
| [RayTracingInstanceCullingResults](Rendering.RayTracingInstanceCullingResults.md) | A structure containing results of the culling operation performed by RayTracingAccelerationStructure.CullInstances. |
| [RayTracingInstanceCullingShaderTagConfig](Rendering.RayTracingInstanceCullingShaderTagConfig.md) | A Shader Tag configuration used by RayTracingAccelerationStructure.CullInstances to filter and classify Materials. |
| [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md) | A testing configuration used in RayTracingAccelerationStructure.CullInstances for adding Renderers to an acceleration structure based on their layer, ShadowCastingMode and Material type. |
| [RayTracingInstanceMaterialConfig](Rendering.RayTracingInstanceMaterialConfig.md) | This structure is used by RayTracingAccelerationStructure.CullInstances function to determine which types of Materials are used by Renderers when populating the acceleration structure with ray tracing instances. |
| [RayTracingInstanceMaterialCRC](Rendering.RayTracingInstanceMaterialCRC.md) | A Material instance id and CRC hash value pair. This information is returned by a RayTracingAccelerationStructure.CullInstances call. |
| [RayTracingInstanceTriangleCullingConfig](Rendering.RayTracingInstanceTriangleCullingConfig.md) | This structure is used by RayTracingAccelerationStructure.CullInstances function to determine triangle culling and vertex winding order for ray tracing instances. |
| [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md) | Parameters you can use to configure ray tracing Mesh instances that are part of a RayTracingAccelerationStructure. |
| [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md) | Parameters you can use to configure ray tracing instances that are part of a RayTracingAccelerationStructure. |
| [RayTracingSubGeometryDesc](Rendering.RayTracingSubGeometryDesc.md) | Struct describing a single ray tracing geometry using spans of memory in the common vertex and index buffer. |
| [RayTracingSubMeshFlagsConfig](Rendering.RayTracingSubMeshFlagsConfig.md) | A structure used by RayTracingAccelerationStructure.CullInstances that defines the RayTracingSubMeshFlags values for different Material types. |
| [ReadCommand](Unity.IO.LowLevel.Unsafe.ReadCommand.md) | Describes the offset, size, and destination buffer of a single read operation. |
| [ReadCommandArray](Unity.IO.LowLevel.Unsafe.ReadCommandArray.md) | An array of ReadCommand instances to pass to AsyncReadManager.Read and AsyncReadManager.ReadDeferred. |
| [ReadHandle](Unity.IO.LowLevel.Unsafe.ReadHandle.md) | You can use this handle to query the status of an asynchronous read operation. Note: To avoid a memory leak, you must call Dispose. |
| [Rect](Rect.md) | A 2D Rectangle defined by X and Y position, width and height. |
| [RectangleLight](Experimental.GlobalIllumination.RectangleLight.md) | A helper structure used to initialize a LightDataGI structure as a rectangle light. |
| [RectInt](RectInt.md) | A 2D Rectangle defined by x, y, width, height with integers. |
| [ReflectionProbeBlendInfo](Rendering.ReflectionProbeBlendInfo.md) | ReflectionProbeBlendInfo contains information required for blending probes. |
| [RefreshRate](RefreshRate.md) | Represents the display refresh rate, or the number of frames the display can show per second. |
| [RenderBuffer](RenderBuffer.md) | Color or depth buffer part of a RenderTexture. |
| [RendererList](Rendering.RendererList.md) | Represents a set of visible GameObjects. |
| [RendererListDesc](Rendering.RendererUtils.RendererListDesc.md) | A high-level struct holding the arguments needed to create a RendererList. |
| [RendererListParams](Rendering.RendererListParams.md) | A low-level struct holding the arguments needed to create a RendererList. |
| [RenderingLayerMask](RenderingLayerMask.md) | The Render Pipeline allows you to use Rendering Layers, which are LayerMasks to make Lights or effects only affect specific Renderers. |
| [RenderParams](RenderParams.md) | Rendering parameters used by various rendering functions. |
| [RenderQueueRange](Rendering.RenderQueueRange.md) | Describes a material render queue range. |
| [RenderStateBlock](Rendering.RenderStateBlock.md) | A set of values that Unity uses to override the GPU's render state. |
| [RenderTargetBinding](Rendering.RenderTargetBinding.md) | Describes a render target with one or more color buffers, a depth/stencil buffer and the associated load/store-actions that are applied when the render target is active. |
| [RenderTargetBlendState](Rendering.RenderTargetBlendState.md) | Values for the blend state. |
| [RenderTargetIdentifier](Rendering.RenderTargetIdentifier.md) | Identifies a RenderTexture for a CommandBuffer. |
| [RenderTargetSetup](RenderTargetSetup.md) | Fully describes setup of RenderTarget. |
| [RenderTextureDescriptor](RenderTextureDescriptor.md) | This struct contains all the information required to create a RenderTexture. It can be copied, cached, and reused to easily create RenderTextures that all share the same properties. Avoid using the default constructor as it does not initialize some flags with the recommended values. |
| [Resolution](Resolution.md) | Represents a display resolution. |
| [Scene](SceneManagement.Scene.md) | The runtime data structure for a scene. |
| [SceneHandle](SceneManagement.SceneHandle.md) | Handle to a scene. This is a wrapper around an EntityId. |
| [ScopedRenderPass](Rendering.ScopedRenderPass.md) | Represents an active render pass until disposed. |
| [ScopedSubPass](Rendering.ScopedSubPass.md) | Represents an active sub pass until disposed. |
| [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md) | Parameters that configure a culling operation in the Scriptable Render Pipeline. |
| [ScriptableRenderContext](Rendering.ScriptableRenderContext.md) | Defines state and drawing commands that custom render pipelines use. |
| [ScriptPlayable<T0>](Playables.ScriptPlayable_1.md) | A IPlayable implementation that contains a PlayableBehaviour for the PlayableGraph. PlayableBehaviour can be used to write custom Playable that implement their own PrepareFrame callback. |
| [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md) | A IPlayableOutput implementation that contains a script output for the a PlayableGraph. |
| [SecondarySpriteTexture](SecondarySpriteTexture.md) | Encapsulates a Texture2D and its shader property name to give Sprite-based renderers access to a secondary texture, in addition to the main Sprite texture. |
| [SecondaryTileData](WSA.SecondaryTileData.md) | Defines the default look of secondary tile. |
| [SemanticMeaning](Windows.Speech.SemanticMeaning.md) | Semantic meaning is a collection of semantic properties of a recognized phrase. These semantic properties can be specified in SRGS grammar files. |
| [ShaderKeyword](Rendering.ShaderKeyword.md) | Represents an identifier for a specific code path in a shader. |
| [ShaderKeywordSet](Rendering.ShaderKeywordSet.md) | A collection of ShaderKeyword that represents a specific shader variant. |
| [ShaderTagId](Rendering.ShaderTagId.md) | Unique identifier for a shader tag name or value. |
| [ShaderWarmupSetup](Experimental.Rendering.ShaderWarmupSetup.md) | The rendering configuration to use when prewarming shader variants. |
| [ShadowCastersCullingInfos](Rendering.ShadowCastersCullingInfos.md) | This structure contains the information to perform shadow casters culling for one camera. |
| [ShadowDrawingSettings](Rendering.ShadowDrawingSettings.md) | Settings for ScriptableRenderContext.DrawShadows. |
| [ShadowSplitData](Rendering.ShadowSplitData.md) | Describes the culling information for a given shadow split (e.g. directional cascade). |
| [SortingLayer](SortingLayer.md) | SortingLayer allows you to set the render order of multiple sprites easily. There is always a default SortingLayer named "Default" which all sprites are added to initially. Added more SortingLayers to easily control the order of rendering of groups of sprites. Layers can be ordered before or after the default layer. |
| [SortingLayerRange](Rendering.SortingLayerRange.md) | Describes a renderer's sorting layer range. |
| [SortingSettings](Rendering.SortingSettings.md) | This struct describes the methods to sort objects during rendering. |
| [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md) | Spherical harmonics up to the second order (3 bands, 9 coefficients). |
| [SpotLight](Experimental.GlobalIllumination.SpotLight.md) | A helper structure used to initialize a LightDataGI structure as a spot light. |
| [SpotLightBoxShape](Experimental.GlobalIllumination.SpotLightBoxShape.md) | Use this Struct to help initialize a LightDataGI structure as a box-shaped spot light. |
| [SpotLightPyramidShape](Experimental.GlobalIllumination.SpotLightPyramidShape.md) | Use this Struct to help initialize a LightDataGI structure as a pyramid-shaped spot light. |
| [SpriteBone](U2D.SpriteBone.md) | Stores a set of information that describes the bind pose of this Sprite. |
| [StencilState](Rendering.StencilState.md) | Values for the stencil state. |
| [SubMeshDescriptor](Rendering.SubMeshDescriptor.md) | Contains information about a single sub-mesh of a Mesh. |
| [SubPassDescriptor](Rendering.SubPassDescriptor.md) | Structure discribing a single native subpass. |
| [TagHandle](TagHandle.md) | A handle to one of the tag values that can be applied to a GameObject. |
| [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md) | Structure that represents texture mipmap limit settings. |
| [TextureMixerPlayable](Experimental.Playables.TextureMixerPlayable.md) | An implementation of IPlayable that allows mixing two textures. |
| [TexturePlayableOutput](Experimental.Playables.TexturePlayableOutput.md) | An IPlayableOutput implementation that will be used to manipulate textures. |
| [ThreadedBatchContext](Rendering.ThreadedBatchContext.md) | Thread-safe and Burst-safe API for interacting with a BatchRendererGroup from Burst jobs. |
| [TimeUpdate](PlayerLoop.TimeUpdate.md) | Update phase in the native player loop that waits for the operating system (OS) to flip the back buffer to the display and update the time in the engine. |
| [TransformAccess](Jobs.TransformAccess.md) | Represents the position, rotation and scale of an object. |
| [TransformAccessArray](Jobs.TransformAccessArray.md) | TransformAccessArray. |
| [TransformHandle](TransformHandle.md) | Position, rotation and scale of an object. |
| [Update](PlayerLoop.Update.md) | Update phase in the native player loop. |
| [Vector2](Vector2.md) | Representation of 2D vectors and points. |
| [Vector2Int](Vector2Int.md) | Representation of 2D vectors and points using integers. |
| [Vector3](Vector3.md) | Representation of 3D vectors and points. |
| [Vector3Int](Vector3Int.md) | Representation of 3D vectors and points using integers. |
| [Vector4](Vector4.md) | Representation of four-dimensional vectors. |
| [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md) | Information about a single VertexAttribute of a Mesh vertex. |
| [VisibleLight](Rendering.VisibleLight.md) | Holds data of a visible light. |
| [VisibleReflectionProbe](Rendering.VisibleReflectionProbe.md) | Holds data of a visible reflection reflectionProbe. |
| [VulkanDeviceFilterData](VulkanDeviceFilterData.md) | Set of parameters used to define an Android device or group of Android devices. |
| [VulkanGraphicsJobsDeviceFilterData](VulkanGraphicsJobsDeviceFilterData.md) | Set of parameters used to define Android device criteria for selecting specified Graphics Jobs modes. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [ActivityIndicatorStyle](iOS.ActivityIndicatorStyle.md) | ActivityIndicator Style (iOS Specific). |
| [Allocator](Unity.Collections.Allocator.md) | Sets which allocation type to use for a NativeArray. |
| [AmbientMode](Rendering.AmbientMode.md) | Ambient lighting mode. |
| [AndroidActivityIndicatorStyle](AndroidActivityIndicatorStyle.md) | ActivityIndicator Style (Android Specific). |
| [AngularFalloffType](Experimental.GlobalIllumination.AngularFalloffType.md) | Sets the method to use to compute the angular attenuation of spot lights. |
| [AnisotropicFiltering](AnisotropicFiltering.md) | Anisotropic filtering mode. |
| [ApplicationInstallMode](ApplicationInstallMode.md) | Installation mode of an application, such as a store installation or developer build. |
| [ApplicationMemoryUsage](ApplicationMemoryUsage.md) | Describes the application memory usage level. |
| [ApplicationSandboxType](ApplicationSandboxType.md) | Application sandbox type. |
| [ArchiveStatus](Unity.IO.Archive.ArchiveStatus.md) | Options for tracking the status of the archive operation. |
| [AssetLoadingSubsystem](Unity.IO.LowLevel.Unsafe.AssetLoadingSubsystem.md) | Subsystem tags for the read request, describing broad asset type or subsystem that triggered the read request. |
| [AtomicSafetyErrorType](Unity.Collections.LowLevel.Unsafe.AtomicSafetyErrorType.md) | Error code for errors related to accessing native container instances in different situations. |
| [AudioType](AudioType.md) | The format type of the imported (native) data. |
| [BatchBufferTarget](Rendering.BatchBufferTarget.md) | Expected target for the buffer passed to BatchRendererGroup.AddBatch. |
| [BatchCullingFlags](Rendering.BatchCullingFlags.md) | Additional parameters for the current culling context |
| [BatchCullingProjectionType](Rendering.BatchCullingProjectionType.md) | The projection type of a view that is being culled. |
| [BatchCullingViewType](Rendering.BatchCullingViewType.md) | The type of an object that is requesting culling. |
| [BatchDrawCommandFlags](Rendering.BatchDrawCommandFlags.md) | Rendering options for the BatchDrawCommand struct. |
| [BatchDrawCommandType](Rendering.BatchDrawCommandType.md) | Enumerates the different draw command types a BatchRendererGroup can draw. |
| [BatteryStatus](BatteryStatus.md) | Enumeration for SystemInfo.batteryStatus which represents the current status of the device's battery. |
| [BlendMode](Rendering.BlendMode.md) | Blend mode for controlling the blending. |
| [BlendOp](Rendering.BlendOp.md) | Blend operation. |
| [BlendShapeBufferLayout](Rendering.BlendShapeBufferLayout.md) | Determines the data that Unity returns when you call Mesh.GetBlendShapeBuffer. |
| [BuiltinRenderTextureType](Rendering.BuiltinRenderTextureType.md) | Built-in temporary render textures produced during camera's rendering. |
| [BuiltinShaderDefine](Rendering.BuiltinShaderDefine.md) | Defines set by editor when compiling shaders, based on the target platform and GraphicsTier. |
| [BuiltinShaderMode](Rendering.BuiltinShaderMode.md) | Built-in shader modes used by GraphicsSettings. |
| [BuiltinShaderType](Rendering.BuiltinShaderType.md) | Built-in shader types used by GraphicsSettings. |
| [CameraClearFlags](CameraClearFlags.md) | Values for Camera.clearFlags, determining what to clear when rendering a Camera. |
| [CameraEvent](Rendering.CameraEvent.md) | Defines a place in camera's rendering to attach CommandBuffer objects to. |
| [CameraHDRMode](Rendering.CameraHDRMode.md) | The HDR mode to use for rendering. |
| [CameraLateLatchMatrixType](Rendering.CameraLateLatchMatrixType.md) | The types of camera matrices that support late latching. |
| [CameraType](CameraType.md) | Describes different types of camera. |
| [CaptureFlags](Unity.Profiling.Memory.CaptureFlags.md) | Flags that specify what kind of data to capture in a snapshot. |
| [CapturePixelFormat](Windows.WebCam.CapturePixelFormat.md) | The encoded image or video pixel format to use for PhotoCapture and VideoCapture. |
| [ColorGamut](ColorGamut.md) | Represents a color gamut. |
| [ColorPrimaries](ColorPrimaries.md) | Represents a color space based on its set of red, green, and blue color primaries. |
| [ColorSpace](ColorSpace.md) | Color space for player settings. |
| [ColorWriteMask](Rendering.ColorWriteMask.md) | Specifies which color components will get written into the target framebuffer. |
| [CommandBufferExecutionFlags](Rendering.CommandBufferExecutionFlags.md) | Flags describing the intention for how the command buffer will be executed. Set these via CommandBuffer.SetExecutionFlags. |
| [CompareFunction](Rendering.CompareFunction.md) | Depth or stencil comparison function. |
| [CompressionLevel](CompressionLevel.md) | Compression Levels relate to how much time should be spent compressing Assets into an Asset Bundle. |
| [CompressionType](CompressionType.md) | Compression Method for Asset Bundles. |
| [ComputeBufferMode](ComputeBufferMode.md) | Intended usage of the buffer. |
| [ComputeBufferType](ComputeBufferType.md) | ComputeBuffer type. |
| [ComputeQueueType](Rendering.ComputeQueueType.md) | Describes the desired characteristics with respect to prioritisation and load balancing of the queue that a command buffer being submitted via Graphics.ExecuteCommandBufferAsync or [[ScriptableRenderContext.ExecuteCommandBufferAsync] should be sent to. |
| [ConfidenceLevel](Windows.Speech.ConfidenceLevel.md) | Used by KeywordRecognizer, GrammarRecognizer, DictationRecognizer. Phrases under the specified minimum level will be ignored. |
| [ConnectionTarget](Networking.PlayerConnection.ConnectionTarget.md) | The type of the connected target. |
| [CopyTextureSupport](Rendering.CopyTextureSupport.md) | Support for various Graphics.CopyTexture cases. |
| [CubemapFace](CubemapFace.md) | Cubemap face. |
| [CullingOptions](Rendering.CullingOptions.md) | Flags used by ScriptableCullingParameters.cullingOptions to configure a culling operation. |
| [CullMode](Rendering.CullMode.md) | Determines which faces Unity culls. |
| [CursorLockMode](CursorLockMode.md) | How the cursor should behave. |
| [CursorMode](CursorMode.md) | Determines whether the mouse cursor is rendered using software rendering or, on supported platforms, hardware rendering. |
| [CustomMarkerCallbackFlags](Rendering.CustomMarkerCallbackFlags.md) | Flags that determine what custom events get called when native plugin callback is issued. |
| [CustomRenderTextureInitializationSource](CustomRenderTextureInitializationSource.md) | Specify the source of a Custom Render Texture initialization. |
| [CustomRenderTextureUpdateMode](CustomRenderTextureUpdateMode.md) | Frequency of update or initialization of a Custom Render Texture. |
| [CustomRenderTextureUpdateZoneSpace](CustomRenderTextureUpdateZoneSpace.md) | Space in which coordinates are provided for Update Zones. |
| [D3D12Comparator](D3D12Comparator.md) | The comparison operator to be used. |
| [D3D12GraphicsDeviceType](D3D12GraphicsDeviceType.md) | Graphics device underlying backend API type. |
| [DefaultFormat](Experimental.Rendering.DefaultFormat.md) | Use a default format to create either Textures or RenderTextures from scripts based on platform specific capability. |
| [DefaultReflectionMode](Rendering.DefaultReflectionMode.md) | Default reflection mode. |
| [DepthTextureMode](DepthTextureMode.md) | Depth texture generation mode for Camera. |
| [DeviceGeneration](tvOS.DeviceGeneration.md) | tvOS device generation. |
| [DeviceGeneration](iOS.DeviceGeneration.md) | iOS device generation. |
| [DeviceType](DeviceType.md) | Enumeration for SystemInfo.deviceType, denotes a coarse grouping of kinds of devices. |
| [DictationCompletionCause](Windows.Speech.DictationCompletionCause.md) | Represents the reason why dictation session has completed. |
| [DictationTopicConstraint](Windows.Speech.DictationTopicConstraint.md) | DictationTopicConstraint enum specifies the scenario for which a specific dictation recognizer should optimize. |
| [DirectorUpdateMode](Playables.DirectorUpdateMode.md) | Defines what time source is used to update a Director graph. |
| [DirectorWrapMode](Playables.DirectorWrapMode.md) | Wrap mode for Playables. |
| [DistanceMetric](Rendering.DistanceMetric.md) | Type of sorting to use while rendering. |
| [DrivenTransformProperties](DrivenTransformProperties.md) | An enumeration of transform properties that can be driven on a RectTransform by an object. |
| [EnforceJobResult](Unity.Collections.LowLevel.Unsafe.EnforceJobResult.md) | Enumerates the possible values returned by AtomicSafetyHandle methods that wait for all jobs accessing the native container associated with the handle to finish. |
| [FalloffType](Experimental.GlobalIllumination.FalloffType.md) | The falloff models to use for a light baking backend. |
| [FastMemoryFlags](Rendering.FastMemoryFlags.md) | Control Fast Memory render target layout. |
| [FileReadType](Unity.IO.LowLevel.Unsafe.FileReadType.md) | The type of file read requested from the AsyncReadManager. |
| [FileState](Unity.IO.LowLevel.Unsafe.FileState.md) | Defines the possible existential states of a file. |
| [FileStatus](Unity.IO.LowLevel.Unsafe.FileStatus.md) | The possible statuses of a FileHandle. |
| [FilterMode](FilterMode.md) | Filtering mode for textures. Corresponds to the settings in a texture inspector. |
| [FindObjectsInactive](FindObjectsInactive.md) | Options to control whether object find functions return inactive objects. |
| [FindObjectsSortMode](FindObjectsSortMode.md) | Options to specify if and how to sort objects returned by a function. |
| [FogMode](FogMode.md) | Fog mode to use. |
| [Folder](WSA.Folder.md) | List of accessible folders on Windows Store Apps. |
| [ForcedCrashCategory](Diagnostics.ForcedCrashCategory.md) | Specifies the category of crash to cause when calling ForceCrash(). |
| [FormatSwizzle](Rendering.FormatSwizzle.md) | Graphics Format Swizzle. |
| [FoveatedRenderingCaps](Rendering.FoveatedRenderingCaps.md) | Capabilities of the foveated rendering implementation. |
| [FoveatedRenderingMode](Rendering.FoveatedRenderingMode.md) | Operation mode for the foveated rendering system. |
| [FrameCaptureDestination](Apple.FrameCaptureDestination.md) | Destination of Frame Capture This is a wrapper for MTLCaptureDestination. |
| [FullScreenMode](FullScreenMode.md) | Options for the application's full-screen mode, such as windowed or exclusive full-screen. For information on platform compatibility, refer to the description of each mode. |
| [FullScreenMovieControlMode](FullScreenMovieControlMode.md) | Describes options for displaying movie playback controls. |
| [FullScreenMovieScalingMode](FullScreenMovieScalingMode.md) | Describes scaling modes for displaying movies. |
| [GizmoSubset](Rendering.GizmoSubset.md) | Specifies whether gizmos render before or after postprocessing for a camera render. |
| [GradientMode](GradientMode.md) | Color interpolation mode used by Gradient. |
| [GraphicsDeviceType](Rendering.GraphicsDeviceType.md) | Graphics device underlying backend API type. |
| [GraphicsFenceType](Rendering.GraphicsFenceType.md) | The type of GraphicFence. |
| [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) | Use this format to create Textures or RenderTextures from scripts. |
| [GraphicsFormatUsage](Experimental.Rendering.GraphicsFormatUsage.md) | Use this format usages to figure out the capabilities of specific GraphicsFormat |
| [GraphicsJobsFilterMode](GraphicsJobsFilterMode.md) | Enumerates Graphics Jobs modes to use when device filtering. |
| [GraphicsTextureDescriptorFlags](Rendering.GraphicsTextureDescriptorFlags.md) | The rendering and read/write access mode of a GraphicsTexture. |
| [GraphicsTextureState](Rendering.GraphicsTextureState.md) | The state of a GraphicsTexture. |
| [GraphicsTier](Rendering.GraphicsTier.md) | An enum that represents graphics tiers. |
| [HDRDisplayBitDepth](HDRDisplayBitDepth.md) | Options for the number of bits for HDR output in each color channel of swap chain buffers. Applicable when an HDR display is active. |
| [HDRDisplaySupportFlags](HDRDisplaySupportFlags.md) | A set of flags that describe the level of HDR display support available on the GPU and driver. |
| [HideFlags](HideFlags.md) | Bit mask that controls object destruction, saving and visibility in inspectors. |
| [IndexFormat](Rendering.IndexFormat.md) | Format of the mesh index buffer data. |
| [InspectorSort](InspectorSort.md) | Defines if enum should be shown sorted by name or by value. |
| [InspectorSortDirection](InspectorSortDirection.md) | Defines if enum should be shown in ascending or descending order. |
| [IntegrityCheckLevel](IntegrityCheckLevel.md) | Enumeration specifying a integrity check level.Additional resources: Debug.CheckIntegrity |
| [KeyCode](KeyCode.md) | The code to use for identifying input. These codes map directly to a physical key on the keyboard or language-dependent keys. |
| [LightEvent](Rendering.LightEvent.md) | Defines a place in light's rendering to attach CommandBuffer objects to. |
| [LightmapBakeType](LightmapBakeType.md) | Enum describing what part of a light contribution can be baked. |
| [LightmapCompression](LightmapCompression.md) | A set of options for the level of compression the Editor uses for lightmaps. |
| [LightmapsMode](LightmapsMode.md) | Lightmap (and lighting) configuration mode, controls how lightmaps interact with lighting and what kind of information they store. |
| [LightmapsModeLegacy](LightmapsModeLegacy.md) | Single, dual, or directional lightmaps rendering mode, used only in GIWorkflowMode.Legacy |
| [LightMode](Experimental.GlobalIllumination.LightMode.md) | The light mode a light baking backend uses. |
| [LightProbeOutsideHullStrategy](Rendering.LightProbeOutsideHullStrategy.md) | Defines the way Unity chooses a probe to light a Renderer that is lit by Light Probes but positioned outside the bounds of the Light Probe tetrahedral hull. |
| [LightProbeUsage](Rendering.LightProbeUsage.md) | Light probe interpolation type. |
| [LightRenderMode](LightRenderMode.md) | How the Light is rendered. |
| [LightShadowCasterMode](LightShadowCasterMode.md) | Allows mixed lights to control shadow caster culling when Shadowmasks are present. |
| [LightShadowResolution](Rendering.LightShadowResolution.md) | Shadow resolution options for a Light. |
| [LightShadows](LightShadows.md) | Shadow casting options for a Light. |
| [LightType](LightType.md) | The type of a Light. |
| [LightType](Experimental.GlobalIllumination.LightType.md) | The light type. |
| [LightUnit](Rendering.LightUnit.md) | The unit of a Light's intensity. |
| [LineAlignment](LineAlignment.md) | Control the direction lines face, when using the LineRenderer or TrailRenderer. |
| [LineTextureMode](LineTextureMode.md) | Choose how textures are applied to Lines and Trails. |
| [LoadSceneMode](SceneManagement.LoadSceneMode.md) | Used when loading a Scene in a player. |
| [LocalPhysicsMode](SceneManagement.LocalPhysicsMode.md) | Provides options for 2D and 3D local physics. |
| [LODFadeMode](LODFadeMode.md) | The LOD (level of detail) fade modes. Modes other than LODFadeMode.None will result in Unity calculating a blend factor for blending/interpolating between two neighbouring LODs and pass it to your shader. |
| [LogOption](LogOption.md) | Option flags for specifying special treatment of a log message. |
| [LogType](LogType.md) | The type of the log message in Debug.unityLogger.Log or delegate registered with Application.RegisterLogCallback. |
| [MachineLearningDataType](Rendering.MachineLearningDataType.md) | Format of a machine learning tensor data. |
| [MachineLearningOperatorType](Rendering.MachineLearningOperatorType.md) | Type of a machine learning operator. |
| [MarkerFlags](Unity.Profiling.LowLevel.MarkerFlags.md) | Profiler marker usage flags. |
| [MaterialGlobalIlluminationFlags](MaterialGlobalIlluminationFlags.md) | How the material interacts with lightmaps and lightprobes. |
| [MaterialPropertyType](MaterialPropertyType.md) | The type of a given material property. |
| [MeshTopology](MeshTopology.md) | Specifies how the indices in a mesh's index buffer are used to construct geometry. |
| [MeshUpdateFlags](Rendering.MeshUpdateFlags.md) | Mesh data update flags. |
| [MixedLightingMode](MixedLightingMode.md) | Enum describing what lighting mode to be used with Mixed lights. |
| [MotionVectorGenerationMode](MotionVectorGenerationMode.md) | The type of motion vectors that should be generated. |
| [NativeArrayOptions](Unity.Collections.NativeArrayOptions.md) | Options for controlling how memory is cleared. |
| [NativeLeakDetectionMode](Unity.Collections.NativeLeakDetectionMode.md) | Sets which native leak memory leak detection mode to use. |
| [NetworkReachability](NetworkReachability.md) | Describes network reachability options. |
| [NPOTSupport](NPOTSupport.md) | NPOT textures support. |
| [OpaqueSortMode](Rendering.OpaqueSortMode.md) | Opaque object sorting mode of a Camera. |
| [OpenGLESVersion](Rendering.OpenGLESVersion.md) | Specifies the OpenGL ES version. |
| [OperatingSystemFamily](OperatingSystemFamily.md) | Enumeration for SystemInfo.operatingSystemFamily. |
| [PassType](Rendering.PassType.md) | Shader pass type for Unity's lighting pipeline. |
| [PerObjectData](Rendering.PerObjectData.md) | What kind of per-object data to setup during rendering. |
| [PersistentListenerMode](Events.PersistentListenerMode.md) | The mode that a listener is operating in. |
| [PhotoCaptureFileOutputFormat](Windows.WebCam.PhotoCaptureFileOutputFormat.md) | Image Encoding Format. |
| [PlayableTraversalMode](Playables.PlayableTraversalMode.md) | Traversal mode for Playables. |
| [PlayState](Playables.PlayState.md) | Status of a Playable. |
| [PrimitiveType](PrimitiveType.md) | The various primitives that can be created using the GameObject.CreatePrimitive function. |
| [Priority](Unity.IO.LowLevel.Unsafe.Priority.md) | The priority level attached to the AsyncReadManager read request. |
| [ProcessingState](Unity.IO.LowLevel.Unsafe.ProcessingState.md) | The state of the read request at the time of retrieval of AsyncReadManagerMetrics. |
| [ProfilerArea](Profiling.ProfilerArea.md) | The different areas of profiling, corresponding to the charts in ProfilerWindow. |
| [ProfilerCategoryColor](Unity.Profiling.ProfilerCategoryColor.md) | Profiler category colors enum. |
| [ProfilerCategoryFlags](Unity.Profiling.ProfilerCategoryFlags.md) | Options for determining if a Profiler category is built into Unity by default. |
| [ProfilerCounterOptions](Unity.Profiling.ProfilerCounterOptions.md) | Use ProfilerCounterOptions to specify configuration options when creating a ProfilerCounter or ProfilerCounterValue. |
| [ProfilerFlowEventType](Unity.Profiling.ProfilerFlowEventType.md) | Defines Profiler flow event type. |
| [ProfilerMarkerDataType](Unity.Profiling.LowLevel.ProfilerMarkerDataType.md) | Options for the Profiler metadata type. |
| [ProfilerMarkerDataUnit](Unity.Profiling.ProfilerMarkerDataUnit.md) | Options for Profiler marker data unit types. |
| [ProfilerRecorderOptions](Unity.Profiling.ProfilerRecorderOptions.md) | ProfilerRecorder lifecycle and collection options. |
| [RayTracingAccelerationStructureBuildFlags](Rendering.RayTracingAccelerationStructureBuildFlags.md) | Specifies how Unity builds the acceleration structure on the GPU. |
| [RayTracingInstanceCullingFlags](Rendering.RayTracingInstanceCullingFlags.md) | Flags used by RayTracingAccelerationStructure.CullInstances. |
| [RayTracingMode](Experimental.Rendering.RayTracingMode.md) | Options for updating a ray tracing instance added to a RayTracingAccelerationStructure. |
| [RayTracingSubMeshFlags](Rendering.RayTracingSubMeshFlags.md) | Flags that determine how rays intersect the geometry for each submesh relative to Material type during ray tracing. |
| [ReadStatus](Unity.IO.LowLevel.Unsafe.ReadStatus.md) | The state of an asynchronous file request. |
| [RealtimeGICPUUsage](Rendering.RealtimeGICPUUsage.md) | How much CPU usage to assign to the final lighting calculations at runtime. |
| [ReceiveGI](ReceiveGI.md) | This property only takes effect if you enable a global illumination setting such as Baked Global Illumination or Enlighten Realtime Global Illumination for the target Scene. When you enable ReceiveGI, you can determine whether illumination data at runtime will come from Light Probes or Lightmaps. When you set ReceiveGI to Lightmaps, the Mesh Renderer receives global illumination from lightmaps. That means the Renderer is included in lightmap atlases, possibly increasing their size, memory consumption and storage costs. Calculating global illumination values for texels in this Renderer also adds to bake times. When you set ReceiveGI to Light Probes, the Mesh Renderer is not assigned space in lightmap atlases. Instead it receives global illumination stored by Light Probes in the target Scene. This can reduce bake times by avoiding the memory consumption and storage cost associated with lightmaps. ReceiveGI is only editable if you enable StaticEditorFlags.ContributeGI for the GameObject associated with the target Mesh Renderer. Otherwise this property defaults to the Light Probes setting. |
| [ReflectionCubemapCompression](Rendering.ReflectionCubemapCompression.md) | Determines how Unity will compress baked reflection cubemap. |
| [ReflectionProbeClearFlags](Rendering.ReflectionProbeClearFlags.md) | Values for ReflectionProbe.clearFlags, determining what to clear when rendering a ReflectionProbe. |
| [ReflectionProbeMode](Rendering.ReflectionProbeMode.md) | Reflection probe's update mode. |
| [ReflectionProbeRefreshMode](Rendering.ReflectionProbeRefreshMode.md) | An enum describing the way a real-time reflection probe refreshes in the Player. |
| [ReflectionProbeSortingCriteria](Rendering.ReflectionProbeSortingCriteria.md) | Visible reflection probes sorting options. |
| [ReflectionProbeTimeSlicingMode](Rendering.ReflectionProbeTimeSlicingMode.md) | Options for distributing the update workload of a reflection probe, if ReflectionProbe.mode is set to ReflectionProbeMode.Realtime and ReflectionProbe.refreshMode is set to ReflectionProbeRefreshMode.EveryFrame. |
| [ReflectionProbeUsage](Rendering.ReflectionProbeUsage.md) | Reflection Probe usage. |
| [RenderBufferLoadAction](Rendering.RenderBufferLoadAction.md) | This enum describes what should be done on the render target when it is activated (loaded). |
| [RenderBufferStoreAction](Rendering.RenderBufferStoreAction.md) | This enum describes what should be done on the render target when the GPU is done rendering into it. |
| [RendererListStatus](Rendering.RendererListStatus.md) | Options that represent the result of a ScriptableRenderContext.QueryRendererList operation. |
| [RenderingPath](RenderingPath.md) | Rendering path of a Camera. |
| [RenderingThreadingMode](Rendering.RenderingThreadingMode.md) | Options for the application's actual rendering threading mode. |
| [RenderQueue](Rendering.RenderQueue.md) | The order in which Unity renders objects. |
| [RenderStateMask](Rendering.RenderStateMask.md) | Specifies which parts of the render state that is overriden. |
| [RenderTargetFlags](Rendering.RenderTargetFlags.md) | This enum describes optional flags for the RenderTargetBinding structure. |
| [RenderTextureCreationFlags](RenderTextureCreationFlags.md) | Set of flags that control the state of a newly-created RenderTexture. |
| [RenderTextureFormat](RenderTextureFormat.md) | Format of a RenderTexture. |
| [RenderTextureMemoryless](RenderTextureMemoryless.md) | Flags enumeration of the render texture memoryless modes. |
| [RenderTextureReadWrite](RenderTextureReadWrite.md) | Color space conversion mode of a RenderTexture. |
| [RenderTextureSubElement](Rendering.RenderTextureSubElement.md) | Types of data that you can encapsulate within a render texture. |
| [RTClearFlags](Rendering.RTClearFlags.md) | Flags that determine which render targets Unity clears when you use CommandBuffer.ClearRenderTarget. |
| [RuntimeInitializeLoadType](RuntimeInitializeLoadType.md) | Specifies when to get a callback during the startup of the runtime or when entering play mode in the Editor. Used with RuntimeInitializeOnLoadMethodAttribute. |
| [RuntimePlatform](RuntimePlatform.md) | The platform application is running. Returned by Application.platform. |
| [ScheduleMode](Unity.Jobs.LowLevel.Unsafe.ScheduleMode.md) | Options for scheduling a managed job. |
| [ScreenOrientation](ScreenOrientation.md) | Describes screen orientation. |
| [SearchType](Rendering.SearchType.md) | Describe how to use the path in ResourcePathsBaseAttribute. |
| [SearchViewFlags](Search.SearchViewFlags.md) | Search view flags used to open the Object Picker in various states. |
| [SendMessageOptions](SendMessageOptions.md) | Options for how to send a message. |
| [ShaderConstantType](Rendering.ShaderConstantType.md) | Options for the shader constant value type. |
| [ShaderKeywordType](Rendering.ShaderKeywordType.md) | Type of a shader keyword, eg: built-in or user defined. |
| [ShaderParamType](Rendering.ShaderParamType.md) | Options for the data type of a shader constant's members. |
| [ShaderPropertyFlags](Rendering.ShaderPropertyFlags.md) | Flags that control how a shader property behaves. |
| [ShaderPropertyType](Rendering.ShaderPropertyType.md) | Type of a given shader property. |
| [ShadingRateCombiner](Rendering.ShadingRateCombiner.md) | Constants that specify the shading rate combiner. |
| [ShadingRateCombinerStage](Rendering.ShadingRateCombinerStage.md) | Constants that specify the shading rate combiner stage. |
| [ShadingRateFragmentSize](Rendering.ShadingRateFragmentSize.md) | Constants that specify the shading rate. Not all values are supported by all hardware. Avaibility should be queried first. See ShadingRateInfo.availableFragmentSizes for details.Additional resources: CommandBuffer.SetShadingRateFragmentSize, ShadingRateInfo.supportsPerImageTile, ShadingRateInfo.QueryNativeValue. |
| [ShadowCastingMode](Rendering.ShadowCastingMode.md) | How shadows are cast from this object. |
| [ShadowMapPass](Rendering.ShadowMapPass.md) | Allows precise control over which shadow map passes to execute CommandBuffer objects attached using Light.AddCommandBuffer. |
| [ShadowmaskMode](ShadowmaskMode.md) | The rendering mode of Shadowmask. |
| [ShadowObjectsFilter](ShadowObjectsFilter.md) | The filters that Unity can use when it renders GameObjects in the shadow pass. |
| [ShadowProjection](ShadowProjection.md) | Shadow projection type for Quality Settings. |
| [ShadowQuality](ShadowQuality.md) | Determines which type of shadows should be used. |
| [ShadowResolution](ShadowResolution.md) | Default shadow resolution. Each decrease in quality level halves the resolution of shadows. |
| [ShadowSamplingMode](Rendering.ShadowSamplingMode.md) | Used by CommandBuffer.SetShadowSamplingMode. |
| [SinglePassStereoMode](Rendering.SinglePassStereoMode.md) | Enum type defines the different stereo rendering modes available. |
| [SkinQuality](SkinQuality.md) | The maximum number of bones affecting a single vertex. |
| [SkinWeights](SkinWeights.md) | Skin weights. |
| [SnapAxis](SnapAxis.md) | Defines the axes that can be snapped. |
| [SortingCriteria](Rendering.SortingCriteria.md) | How to sort objects during rendering. |
| [Space](Space.md) | The coordinate spaces in which to apply transformation to a GameObject. |
| [SpeechError](Windows.Speech.SpeechError.md) | Represents an error in a speech recognition system. |
| [SpeechSystemStatus](Windows.Speech.SpeechSystemStatus.md) | Represents the current status of the speech recognition system or a dictation recognizer. |
| [SpriteAlignment](SpriteAlignment.md) | How a Sprite's graphic rectangle is aligned with its pivot point. |
| [SpriteDrawMode](SpriteDrawMode.md) | SpriteRenderer draw mode. |
| [SpriteMaskInteraction](SpriteMaskInteraction.md) | This enum controls the mode under which the sprite will interact with the masking system. |
| [SpriteMeshType](SpriteMeshType.md) | Defines the type of mesh generated for a sprite. |
| [SpritePackingMode](SpritePackingMode.md) | Sprite packing modes for the Sprite Packer. |
| [SpritePackingRotation](SpritePackingRotation.md) | Sprite rotation modes for the Sprite Packer. |
| [SpriteSortPoint](SpriteSortPoint.md) | Determines the position of the Sprite used for sorting the Renderer. |
| [SpriteTileMode](SpriteTileMode.md) | Tiling mode for SpriteRenderer.tileMode. |
| [StackTraceLogType](StackTraceLogType.md) | Stack trace logging options. |
| [StencilOp](Rendering.StencilOp.md) | Specifies the operation that's performed on the stencil buffer when rendering. |
| [StereoTargetEyeMask](StereoTargetEyeMask.md) | Enum values for the Camera's targetEye property. |
| [SubPassFlags](Rendering.SubPassFlags.md) | Flags to indicate specialized native subpass behaviour. |
| [SynchronisationStage](Rendering.SynchronisationStage.md) | The stages of the draw call processing on the GPU. |
| [SynchronisationStageFlags](Rendering.SynchronisationStageFlags.md) | Describes the various stages of GPU processing against which the GraphicsFence can be set and waited against. |
| [SystemGestureDeferMode](iOS.SystemGestureDeferMode.md) | Bit-mask used to control the deferring of system gestures on iOS. |
| [SystemLanguage](SystemLanguage.md) | The language the user's operating system is running in. Returned by Application.systemLanguage. |
| [TerrainQualityOverrides](TerrainQualityOverrides.md) | Flags used by QualitySettings to specify which Terrain fields the quality settings should override. |
| [TextureDimension](Rendering.TextureDimension.md) | Texture "dimension" (type). |
| [TextureFormat](TextureFormat.md) | Format used when creating textures from scripts. |
| [TextureMipmapLimitBiasMode](TextureMipmapLimitBiasMode.md) | An enumeration that represents the bias mode to use for TextureMipmapLimitSettings.limitBias. |
| [TextureWrapMode](TextureWrapMode.md) | Wrap mode for textures. |
| [ThreadPriority](ThreadPriority.md) | Priority of a thread. |
| [TileForegroundText](WSA.TileForegroundText.md) | Style for foreground text on a secondary tile. |
| [TileTemplate](WSA.TileTemplate.md) | Templates for various tile styles. |
| [ToastTemplate](WSA.ToastTemplate.md) | Templates for various toast styles. |
| [TouchScreenKeyboardType](TouchScreenKeyboardType.md) | Enumeration of the different types of supported touchscreen keyboards. |
| [TransferFunction](TransferFunction.md) | Contains electro-optical transfer function (EOTF) options, which describe how the final rendered video signal is converted to physical light intensity on display devices. |
| [TransparencySortMode](TransparencySortMode.md) | Transparent object sorting mode of a Camera. |
| [UISubset](Rendering.UISubset.md) | Bit mask that specifies which UI subset to render when calling ScriptableRenderContext.CreateUIOverlayRendererList. For any frame, UI subsets must be rendered in the following order: UIToolkit\_UGUI, LowLevel. |
| [UnityEventCallState](Events.UnityEventCallState.md) | Controls the scope of UnityEvent callbacks. |
| [UnloadSceneOptions](SceneManagement.UnloadSceneOptions.md) | Scene unloading options passed to SceneManager.UnloadScene. |
| [UserAuthorization](UserAuthorization.md) | Use this enum to request permission from the user’s device for access to system features. |
| [ValidationLevel](ValidationLevel.md) | Enumeration specifying a validation level.Additional resources: Debug.IsValidationLevelEnabled |
| [VertexAttribute](Rendering.VertexAttribute.md) | Options for the attributes a vertex can store in a mesh. |
| [VertexAttributeFormat](Rendering.VertexAttributeFormat.md) | Data type of a VertexAttribute. |
| [VideoShadersIncludeMode](Rendering.VideoShadersIncludeMode.md) | Video shaders mode used by GraphicsSettings. |
| [VRTextureUsage](VRTextureUsage.md) | This enum describes how the RenderTexture is used as a VR eye texture. Instead of using the values of this enum manually, use the value returned by eyeTextureDesc or other VR functions returning a RenderTextureDescriptor. |
| [WaitTimeoutMode](WaitTimeoutMode.md) | Determines which mode of time measurement to use in wait operations. |
| [WebCamMode](Windows.WebCam.WebCamMode.md) | Describes the active mode of the Web Camera resource. |
| [WeightedMode](WeightedMode.md) | Sets which weights to use when calculating curve segments. |
| [WhitePoint](WhitePoint.md) | The reference white point of a color space. |
| [WindowActivationState](WSA.WindowActivationState.md) | Specifies the set of reasons that a windowActivated event was raised. |
| [WrapMode](WrapMode.md) | Determines how time is treated outside of the keyframed range of an AnimationClip or AnimationCurve. |
