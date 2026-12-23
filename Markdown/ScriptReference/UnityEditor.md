---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEditor.html"
source_sha256: 0de051e3d3d0cad2a97596af64ee850d08ab3ee365dbdc8126a2d9f22728c7c4
---

# UnityEditor

## Declaration

```csharp

```

### Description

The UnityEditor assembly implements the editor-specific APIs in Unity. It cannot be referenced by runtime code compiled into players.

### Classes

| Class | Description |
| --- | --- |
| [AdaptivePerformanceBuildHelper<T0>](AdaptivePerformance.Editor.AdaptivePerformanceBuildHelper_1.md) | Base abstract class that provides some common functionality for providers seeking to integrate with management assisted build. |
| [AdaptivePerformanceBuildUtils](AdaptivePerformance.Editor.AdaptivePerformanceBuildUtils.md) | Helper utilities for build-time modifications. |
| [AdaptivePerformanceGeneralSettingsPerBuildTarget](AdaptivePerformance.Editor.AdaptivePerformanceGeneralSettingsPerBuildTarget.md) | Container class that holds general settings for each build target group installed in Unity. |
| [AdaptivePerformancePackageMetadataStore](AdaptivePerformance.Editor.Metadata.AdaptivePerformancePackageMetadataStore.md) | Provide access to the metadata store. Currently only usable as a way to assign and remove loaders to or from an AdaptivePerformanceManagerSettings instance. |
| [AdaptivePerformanceSupportedBuildTargetAttribute](AdaptivePerformance.Editor.AdaptivePerformanceSupportedBuildTargetAttribute.md) | Build attribute to identify which platforms a loader supports. |
| [AddAndRemoveRequest](PackageManager.Requests.AddAndRemoveRequest.md) | Represents an asynchronous request to add package dependencies to the project, remove package dependencies from the project, or both. |
| [AddedComponent](SceneManagement.AddedComponent.md) | Class with information about a component that has been added to a Prefab instance. |
| [AddedGameObject](SceneManagement.AddedGameObject.md) | Class with information about a GameObject that has been added as a child under a Prefab instance. |
| [AddRequest](PackageManager.Requests.AddRequest.md) | Represents an asynchronous request to add a package to the project. |
| [AdvancedDropdown](IMGUI.Controls.AdvancedDropdown.md) | Inherit from this class to implement your own drop-down control. |
| [AdvancedDropdownItem](IMGUI.Controls.AdvancedDropdownItem.md) | Items that build the drop-down list. |
| [AdvancedDropdownState](IMGUI.Controls.AdvancedDropdownState.md) | The state of the drop-down. This Object can be serialized. |
| [AdvancedObjectSelectorAttribute](SearchService.AdvancedObjectSelectorAttribute.md) | This attribute lets you register a custom advanced object selector. |
| [AdvancedObjectSelectorValidatorAttribute](SearchService.AdvancedObjectSelectorValidatorAttribute.md) | This attribute lets you register a custom advanced object selector validator. |
| [AdvertisementSettings](Advertisements.AdvertisementSettings.md) | Editor API for the Unity Services editor feature. Normally UnityAds is enabled from the Services window, but if writing your own editor extension, this API can be used. |
| [AnalyticsSettings](Analytics.AnalyticsSettings.md) | Editor API for the Unity Services editor feature. Normally Analytics is enabled from the Services window, but if writing your own editor extension, this API can be used. |
| [AndroidAssetPackImporter](AndroidAssetPackImporter.md) | Represents an Android asset pack directory in a project. |
| [AnimationClipCurveData](AnimationClipCurveData.md) | An AnimationClipCurveData object contains all the information needed to identify a specific curve in an AnimationClip. The curve animates a specific property of a component / material attached to a game object / animated bone. |
| [AnimationMode](AnimationMode.md) | AnimationMode is used by the AnimationWindow to store properties modified by the AnimationClip playback. |
| [AnimationModeDriver](AnimationModeDriver.md) | AnimationMode uses AnimationModeDriver to identify the animation driver. |
| [AnimationUtility](AnimationUtility.md) | Editor utility functions for modifying animation clips. |
| [AnimationWindow](AnimationWindow.md) | Use the AnimationWindow class to select and edit Animation clips. |
| [AnimatorController](Animations.AnimatorController.md) | The Animator Controller controls animation through layers with state machines, controlled by parameters. |
| [AnimatorControllerLayer](Animations.AnimatorControllerLayer.md) | Contains a state machine that controls animations of a model or parts of it. |
| [AnimatorState](Animations.AnimatorState.md) | Represents a state in a state machine. |
| [AnimatorStateMachine](Animations.AnimatorStateMachine.md) | A graph controlling the interaction of states. Each state references a motion. |
| [AnimatorStateTransition](Animations.AnimatorStateTransition.md) | Transitions define when and how the state machine switch from one state to another. AnimatorStateTransition always originate from an Animator State (or AnyState) and have timing parameters. |
| [AnimatorTransition](Animations.AnimatorTransition.md) | Transitions define when and how the state machine switch from on state to another. AnimatorTransition always originate from a StateMachine or a StateMachine entry. They do not define timing parameters. |
| [AnimatorTransitionBase](Animations.AnimatorTransitionBase.md) | Base class for animator transitions. Transitions define when and how the state machine switches from one state to another. |
| [AnimBool](AnimatedValues.AnimBool.md) | Lerp from 0 - 1. |
| [AnimFloat](AnimatedValues.AnimFloat.md) | An animated float value. |
| [AnimQuaternion](AnimatedValues.AnimQuaternion.md) | An animated Quaternion value. |
| [AnimVector3](AnimatedValues.AnimVector3.md) | An animated Vector3 value. |
| [ApplicationTitleDescriptor](ApplicationTitleDescriptor.md) | Utility class containing all the information necessary to format Unity Editor main window title. All the various fields are concatenated to create a fully formed title. If only ApplicationTitleDescriptor.title is provided, this will become the complete title. |
| [ApplyRulesIfGraphicsAPIAttribute](ShaderKeywordFilter.ApplyRulesIfGraphicsAPIAttribute.md) | Enable or disable shader keyword filter attributes based on the graphics API. |
| [ApplyRulesIfNotGraphicsAPIAttribute](ShaderKeywordFilter.ApplyRulesIfNotGraphicsAPIAttribute.md) | Enable or disable shader keyword filter attributes based on the graphics API. |
| [ApplyRulesIfTagsEqualAttribute](ShaderKeywordFilter.ApplyRulesIfTagsEqualAttribute.md) | Enable or disable shader keyword filter attributes based on shader tags. |
| [ApplyRulesIfTagsNotEqualAttribute](ShaderKeywordFilter.ApplyRulesIfTagsNotEqualAttribute.md) | Enable or disable shader keyword filter attributes based on shader tags. |
| [ArcHandle](IMGUI.Controls.ArcHandle.md) | A class for a compound handle to edit an angle and a radius in the Scene view. |
| [ArrayUtility](ArrayUtility.md) | Helpers for builtin arrays. |
| [Assembly](Compilation.Assembly.md) | Class that represents an assembly compiled by Unity. |
| [AssemblyDefinitionException](Compilation.AssemblyDefinitionException.md) | An exception throw for Assembly Definition Files errors. |
| [AssemblyReloadEvents](AssemblyReloadEvents.md) | This class has event dispatchers for assembly reload events. |
| [Asset](VersionControl.Asset.md) | This class containes information about the version control state of an asset. |
| [AssetBundleInfo](Build.Content.AssetBundleInfo.md) | Container for holding asset loading information for an AssetBundle to be built. |
| [AssetDatabase](AssetDatabase.md) | An Interface for accessing assets and performing operations on assets. |
| [AssetDatabaseLoadOperation](AssetDatabaseLoadOperation.md) | This operation allows you to track the progress and access the result of an asynchronus AssetDatabase load operation. |
| [AssetImportContext](AssetImporters.AssetImportContext.md) | Defines the import context for scripted importers during an import event. |
| [AssetImporter](AssetImporter.md) | Provides access to import settings and base functionality for all asset types. |
| [AssetImporterEditor](AssetImporters.AssetImporterEditor.md) | Default editor for all asset importer settings. |
| [AssetList](VersionControl.AssetList.md) | A list of version control information about assets. |
| [AssetLoadInfo](Build.Content.AssetLoadInfo.md) | Container for holding preload information for a given serialized Asset. |
| [AssetModificationProcessor](AssetModificationProcessor.md) | AssetModificationProcessor lets you hook into saving of serialized assets and scenes which are edited inside Unity. |
| [AssetMonitoringUtilities](UIElements.AssetMonitoringUtilities.md) | Utility that manages asset monitoring features of UI Toolkit panels. |
| [AssetPostprocessor](AssetPostprocessor.md) | AssetPostprocessor lets you hook into the import pipeline and run scripts before or after importing assets. |
| [AssetPostprocessorStaticVariableIgnoreAttribute](AssetPostprocessorStaticVariableIgnoreAttribute.md) | Allows you to decorate static variables in AssetPostprocessor and ScriptedImporter classes that should be ignored by the static variable warning system in the Import Activity window.This attribute is introduced to decorate static variables in PostProcessors and ScripttedImporters to prevent warnings about the usage of static variables. Though static variables in these classes can lead to subtle bugs when running on different Asset Import Workers as each worker has its own Mono Domain separate from the Main Editor, this attribute has been added to reduce the noise which could be generated in some difficult to fix situations involving static variables in said clasess. |
| [AssetPreview](AssetPreview.md) | Utility for fetching asset previews by instance ID of assets, See AssetPreview.GetAssetPreview. Since previews are loaded asynchronously methods are provided for requesting if all previews have been fully loaded, see AssetPreview.IsLoadingAssetPreviews. Loaded previews are stored in a cache, the size of the cache can be controlled by calling [AssetPreview.SetPreviewTextureCacheSize]. |
| [AssetSettingsProvider](AssetSettingsProvider.md) | AssetSettingsProvider is a specialization of the SettingsProvider class that converts legacy settings to Unified Settings. Legacy settings include any settings that used the Inspector to modify themselves, such as the \*.asset files under the ProjectSettings folder. Under the hood, AssetSettingsProvider creates an Editor for specific Assets and builds the UI for the Settings window by wrapping the Editor.OnInspectorGUI function.Internally we use this class to wrap our existing settings. |
| [Attacher](Experimental.GraphView.Attacher.md) | Helper object that attaches a visual element next to its target, regarless of their respective location in the visual tree hierarchy. |
| [AudioCurveRendering](AudioCurveRendering.md) | Antialiased curve rendering functionality used by audio tools in the editor. |
| [AudioImporter](AudioImporter.md) | Use this class to modify AudioClip import settings from editor scripts. |
| [AuthorInfo](PackageManager.AuthorInfo.md) | Contains information about the author of a package, including their name, email, and URL. |
| [BakeProgressState](LightTransport.BakeProgressState.md) | Provides progress reporting and cancellation support for asynchronous light baking operations. |
| [BaseAnimValue<T0>](AnimatedValues.BaseAnimValue_1.md) | Abstract base class for Animated Values. |
| [BaseAnimValueNonAlloc<T0>](AnimatedValues.BaseAnimValueNonAlloc_1.md) | Abstract base class that provides an allocation free version of BaseAnimValue. |
| [BaseMask64Field](UIElements.BaseMask64Field.md) | An Editor-only control that lets users one or more options from a list of options. |
| [BaseMaskField<T0>](UIElements.BaseMaskField_1.md) | Base class implementing the shared functionality for editing bit mask values. For more information, refer to UXML element MaskField. |
| [BindingExtensions](UIElements.BindingExtensions.md) | Provides VisualElement extension methods that implement data binding between INotifyValueChanged fields and SerializedObjects. |
| [Blackboard](Experimental.GraphView.Blackboard.md) | GraphElement that enables user to dynamically define members of a Graph (such as fields/properties) grouped by sections (BlackboardSection). |
| [BlackboardField](Experimental.GraphView.BlackboardField.md) | GraphElement that represents a field of a Graph. |
| [BlackboardRow](Experimental.GraphView.BlackboardRow.md) | Collapsible GraphElement that represents a row in a BlackboardSection. |
| [BlackboardSection](Experimental.GraphView.BlackboardSection.md) | GraphElement that represents a section of members in a Blackboard. |
| [BlendTree](Animations.BlendTree.md) | Blend trees are used to blend continuously animation between their children. They can either be 1D or 2D. |
| [BoxBoundsHandle](IMGUI.Controls.BoxBoundsHandle.md) | A compound handle to edit a box-shaped bounding volume in the Scene view. |
| [BrokenPrefabAsset](BrokenPrefabAsset.md) | BrokenPrefabAsset is for Prefab files where the file content cannot be loaded without errors. |
| [BrushesOverlay](TerrainTools.BrushesOverlay.md) | Contains functions that help display Terrain Tools overlays. |
| [BuildAutomationSettings](Build.Profile.BuildAutomationSettings.md) | Provides a set of configuration options you can use to customize the settings used when starting a Cloud Build. |
| [BuildCallbackContext](Build.BuildCallbackContext.md) | Get a BuildCallbackContext object from a IPreprocessBuildWithContext.OnPreprocessBuild or Build.IPreprocessBuildWithContext.OnPostprocessBuild callback. |
| [BuildCallbackVersionAttribute](Build.BuildCallbackVersionAttribute.md) | Attribute to provide a version number for IProcessSceneWithReport callbacks. |
| [BuildFailedException](Build.BuildFailedException.md) | An exception class that represents a failed build. |
| [BuildPipeline](BuildPipeline.md) | API for building players or AssetBundles. |
| [BuildPipelineContext](Build.BuildPipelineContext.md) | Defines the build context for IProcessSceneWithReport during a build event. |
| [BuildPlayerContext](Build.BuildPlayerContext.md) | Get a BuildPlayerContext object from a BuildPlayerProcessor.PrepareForBuild callback. |
| [BuildPlayerProcessor](Build.BuildPlayerProcessor.md) | Extend BuildPlayerProcessor to receive callbacks during a Player build. |
| [BuildPlayerWindow](BuildPlayerWindow.md) | The default build settings window. |
| [BuildProfile](Build.Profile.BuildProfile.md) | Provides a set of configuration settings you can use to build your application on a particular platform. |
| [BuildProfileProviderContainer](AdaptivePerformance.Editor.Metadata.BuildProfileProviderContainer.md) | A container class that contains all provider setting objects used in build profile. This is to accommodate for addComponent API only takes a single object with a type, but we have multiple objects with the same type, and are thus aggregated under this container. |
| [BuildReferenceMap](Build.Content.BuildReferenceMap.md) | Container for holding information about where objects will be serialized in a build. |
| [BuildReport](Build.Reporting.BuildReport.md) | The BuildReport API gives you information about the Unity build process. |
| [BuildUsageCache](Build.Content.BuildUsageCache.md) | Caching object for the Scriptable Build Pipeline. |
| [BuildUsageTagSet](Build.Content.BuildUsageTagSet.md) | Container for holding information about how objects are being used in a build. |
| [CacheServer](CacheServer.md) | This class provides an interface for performing operations on a cache server. |
| [CallbackOrderAttribute](CallbackOrderAttribute.md) | Base class for Attributes that require a callback index. |
| [CameraDescription](AssetImporters.CameraDescription.md) | Represents camera information from an imported file. |
| [CameraEditor](CameraEditor.md) | Unity Camera Editor. |
| [CameraEditorUtils](CameraEditorUtils.md) | Utilities for cameras. |
| [CanEditMultipleObjects](CanEditMultipleObjects.md) | Attribute used to make a custom editor support multi-object editing. |
| [CapsuleBoundsHandle](IMGUI.Controls.CapsuleBoundsHandle.md) | A compound handle to edit a capsule-shaped bounding volume in the Scene view. |
| [ChangeSet](VersionControl.ChangeSet.md) | Wrapper around a changeset description and ID. |
| [ChangeSets](VersionControl.ChangeSets.md) | A list of the ChangeSet class. |
| [ChannelClient](MPE.ChannelClient.md) | ChannelClient is a WebSocket client that connects to Unity's ChannelService, which is a WebSocket server. |
| [ChannelService](MPE.ChannelService.md) | The ChannelService encapsulates a WebSocket server running in Unity. |
| [ClearCacheRequest](PackageManager.Requests.ClearCacheRequest.md) | Represents an asynchronous request to clear the global package cache on the disk. |
| [ClickSelector](Experimental.GraphView.ClickSelector.md) | Selects element on single click. |
| [Client](PackageManager.Client.md) | Use the Unity Package Manager Client class to manage the packages used in a project. |
| [ClipboardUtility](ClipboardUtility.md) | A class containing methods to assist with clipboard operations. |
| [CloudProjectSettings](CloudProjectSettings.md) | Use this class to retrieve information about the currently selected project and the current Unity ID that is logged in. |
| [CloudProjectSettingsEventManager](CloudProjectSettingsEventManager.md) | Manages the events related to the project state. |
| [ClutchShortcutAttribute](ShortcutManagement.ClutchShortcutAttribute.md) | Registers a static method as the action for a clutch shortcut. |
| [CodeEditor](Unity.CodeEditor.CodeEditor.md) | Handles interaction with the code editor. |
| [CollectImportedDependenciesAttribute](AssetImporters.CollectImportedDependenciesAttribute.md) | Use this method attribute to specify which methods declare dependancies on imported assets. The methods are called by AssetDatabase during import. |
| [ColorField](UIElements.ColorField.md) | Makes a field for selecting a color. For more information, refer to UXML element ColorField. |
| [ColorPickerHDRConfig](ColorPickerHDRConfig.md) | Used as input to ColorField to configure the HDR color ranges in the ColorPicker. |
| [CommonRoles](Build.Reporting.CommonRoles.md) | This class provides constant values for some of the common roles used by files in the build. The role of each file in the build is available in BuildFile.role. |
| [CompilationPipeline](Compilation.CompilationPipeline.md) | Methods and properties for script compilation pipeline. |
| [ComputeShaderImporter](ComputeShaderImporter.md) | Define compute shader import settings in the Unity Editor. |
| [ConfigField](VersionControl.ConfigField.md) | Describes the configuration fields of the version control that the user has selected in the Unity Editor. |
| [ConnectedPlayer](Networking.PlayerConnection.ConnectedPlayer.md) | Information of the connected player. |
| [ConsoleWindowUtility](ConsoleWindowUtility.md) | Console Window Utility class. |
| [ContentBuildInterface](Build.Content.ContentBuildInterface.md) | Low level interface for building content for Unity. |
| [ContentDragger](Experimental.GraphView.ContentDragger.md) | Manipulator that allows mouse-dragging of one or more elements. |
| [ContentZoomer](Experimental.GraphView.ContentZoomer.md) | Manipulator that allows zooming in GraphView. |
| [ContextMenuUtility](Actions.ContextMenuUtility.md) | Provides methods to add menu items to the Scene view context menu. |
| [ConvertToPrefabInstanceSettings](ConvertToPrefabInstanceSettings.md) | Settings controlling the behavior of PrefabUtility.ConvertToPrefabInstance. |
| [CoppaDrawer](Connect.CoppaDrawer.md) | A container that fetches the UIElements that draw the COPPA compliance UI and subscribes to its events. |
| [CrashReportingSettings](CrashReporting.CrashReportingSettings.md) | Editor API for the Unity Services editor feature. Normally CrashReporting is enabled from the Services window, but if writing your own editor extension, this API can be used. |
| [CreationToolsGroup](EditorTools.CreationToolsGroup.md) | This class represents the creation tools group. Pass this class’s type to the ToolAttribute.group parameter to place your EditorTool button in the built-in creation tools group in the Tools overlay. |
| [CurveField](UIElements.CurveField.md) | Makes a field for editing an AnimationCurve. For more information, refer to UXML element CurveField. |
| [CustomEditor](CustomEditor.md) | Tells an Editor class which run-time type it's an editor for. |
| [CustomObjectIndexerAttribute](Search.CustomObjectIndexerAttribute.md) | Allows a user to register a custom Indexing function for a specific type. |
| [CustomPivotAttribute](EditorTools.CustomPivotAttribute.md) | Registers a CustomPivotMode or CustomPivotRotation as a custom editor pivot setting. Use the PivotManager API or the Tool Settings overlay's UI to activate a registered setting. |
| [CustomPivotMode](CustomPivotMode.md) | Use this class to implement an editor pivot mode setting. This is the base class from which all custom pivot mode settings are inherited. |
| [CustomPivotRotation](CustomPivotRotation.md) | Use this class to implement an editor pivot rotation setting. This is the base class from which all custom pivot rotation settings are inherited. |
| [CustomPreviewAttribute](CustomPreviewAttribute.md) | Adds an extra preview in the Inspector for the specified type. |
| [CustomPropertyDrawer](CustomPropertyDrawer.md) | Tells a custom PropertyDrawer or DecoratorDrawer which run-time Serializable class or PropertyAttribute it's a drawer for. |
| [DecoratorDrawer](DecoratorDrawer.md) | Base class to derive custom decorator drawers from. |
| [DeeplinkHandlerAttribute](DeeplinkHandlerAttribute.md) | Decorates a public static method to serve as deeplink handler for application-level deeplinks forwarded by the Unity Editor. |
| [DefaultAsset](DefaultAsset.md) | DefaultAsset is used for assets that do not have a specific type (yet). |
| [DefaultLaunchReport](Build.DefaultLaunchReport.md) | Provides information about the application launch. |
| [DefaultLightingExplorerExtension](DefaultLightingExplorerExtension.md) | Default definition for the Lighting Explorer. Can be overridden completely or partially. |
| [DependencyInfo](SceneTemplate.DependencyInfo.md) | A descriptor that stores one of a template Scene's dependency Assets, and specifies whether to clone or reference it when the template is instantiated. |
| [DetailBrushRepresentation](TerrainTools.DetailBrushRepresentation.md) | Represents data associated with the brush used for scattering details. |
| [DeviceSimulator](DeviceSimulation.DeviceSimulator.md) | Class for interacting with a Device Simulator window from a script. |
| [DeviceSimulatorPlugin](DeviceSimulation.DeviceSimulatorPlugin.md) | Extend this class to create a Device Simulator plug-in. |
| [DidReloadScripts](Callbacks.DidReloadScripts.md) | Add this attribute to a method to get a notification after scripts have been reloaded. |
| [DiffuseProfileCallbackAttribute](SpeedTree.Importer.DiffuseProfileCallbackAttribute.md) | This attribute is used as a callback to set SRP specific properties from the importer. |
| [Dispatcher](Search.Dispatcher.md) | The search dispatcher is used to synchronize events from the search provider threads and the main UI threads. |
| [DragAndDrop](DragAndDrop.md) | Editor drag & drop operations. |
| [Dragger](Experimental.GraphView.Dragger.md) | Base manipulator for mouse-dragging elements. |
| [DrawGizmo](DrawGizmo.md) | The DrawGizmo attribute allows you to supply a gizmo renderer for any Component. |
| [Edge](Experimental.GraphView.Edge.md) | The GraphView edge element. |
| [EdgeConnector](Experimental.GraphView.EdgeConnector.md) | Manipulator for creating new edges. |
| [EdgeConnector<T0>](Experimental.GraphView.EdgeConnector_1.md) | Manipulator for creating new edges. |
| [EdgeControl](Experimental.GraphView.EdgeControl.md) | VisualElement that draws the edge lines and detects if mouse is on top of edge. |
| [EdgeDragHelper](Experimental.GraphView.EdgeDragHelper.md) | EdgeDragHelper's constructor. |
| [EdgeDragHelper<T0>](Experimental.GraphView.EdgeDragHelper_1.md) | Edge drag helper class. |
| [EdgeManipulator](Experimental.GraphView.EdgeManipulator.md) | Edge manipulator used to drag edges off ports and reconnect them elsewhere. |
| [Editor](Editor.md) | Derive from this base class to create a custom inspector or editor for your custom object. |
| [EditorAction](Actions.EditorAction.md) | An EditorAction is a temporary tool that can represent either an atomic action or an interactive utility. |
| [EditorAnalytics](EditorAnalytics.md) | Editor API for the EditorAnalytics feature. |
| [EditorAnalyticsSessionInfo](EditorAnalyticsSessionInfo.md) | Provides access to Editor Analytics session information. |
| [EditorApplication](EditorApplication.md) | Provides a collection of static utilities, properties, and events to interact with the Unity Editor application itself. |
| [EditorBuildSettings](EditorBuildSettings.md) | This class allows you to modify the Editor Build Settings via script. |
| [EditorBuildSettingsScene](EditorBuildSettingsScene.md) | Represents entries in the Scenes list, as displayed in the Build Profiles window. |
| [EditorCameraUtils](Rendering.EditorCameraUtils.md) | Utilities for Camera rendering in the Editor. |
| [EditorConnection](Networking.PlayerConnection.EditorConnection.md) | Handles the connection from the Editor to the Player. |
| [EditorDialog](EditorDialog.md) | A collection of static methods to show modal dialog boxes. |
| [EditorGraphicsSettings](Rendering.EditorGraphicsSettings.md) | Editor-specific script interface for Graphics Settings. |
| [EditorGUI](EditorGUI.md) | These work pretty much like the normal GUI functions - and also have matching implementations in EditorGUILayout. |
| [EditorGUILayout](EditorGUILayout.md) | Auto laid out version of EditorGUI. |
| [EditorGUIUtility](EditorGUIUtility.md) | Miscellaneous helper stuff for EditorGUI. |
| [EditorJsonUtility](EditorJsonUtility.md) | Utility functions for working with JSON data and engine objects. |
| [EditorPrefs](EditorPrefs.md) | Stores and accesses Unity Editor preferences. |
| [EditorSceneManager](SceneManagement.EditorSceneManager.md) | Manage scenes in the Editor when it is in Edit mode. |
| [EditorSettings](EditorSettings.md) | User settings for Unity Editor. |
| [EditorSnapSettings](EditorSnapSettings.md) | Control the behavior of handle snapping in the editor. |
| [EditorStyles](EditorStyles.md) | Common GUIStyles used for EditorGUI controls. |
| [EditorTool](EditorTools.EditorTool.md) | Use this class to implement editor tools. This is the base class from which all editor tools are inherited. |
| [EditorToolAttribute](EditorTools.EditorToolAttribute.md) | Registers an EditorTool as either a Global tool or a Component tool for a specific target type. |
| [EditorToolbarButton](Toolbars.EditorToolbarButton.md) | A clickable button used with EditorToolbarElementAttribute. |
| [EditorToolbarDropdown](Toolbars.EditorToolbarDropdown.md) | A clickable dropdown used with EditorToolbarElementAttribute. |
| [EditorToolbarDropdownToggle](Toolbars.EditorToolbarDropdownToggle.md) | A control that is both a toggle and a dropdown used with EditorToolbarElementAttribute. |
| [EditorToolbarElementAttribute](Toolbars.EditorToolbarElementAttribute.md) | The EditorToolbarElement attribute allows you to make available a specific VisualElement for use in an Editor Toolbar. |
| [EditorToolbarFloatField](Toolbars.EditorToolbarFloatField.md) | A float field used with EditorToolbarElementAttribute. |
| [EditorToolbarSlider](Toolbars.EditorToolbarSlider.md) | A clickable slider used with EditorToolbarElementAttribute. |
| [EditorToolbarToggle](Toolbars.EditorToolbarToggle.md) | A toggle displayed as a button. Mainly used inside an Overlay or with EditorToolbarElementAttribute. |
| [EditorToolbarUtility](Toolbars.EditorToolbarUtility.md) | Editor utility functions when working with EditorToolbar. |
| [EditorToolContext](EditorTools.EditorToolContext.md) | Use this class to implement specialized versions of the built-in transform tools. Built-in transform tools include Move, Rotate, Scale, Rect, and Transform. |
| [EditorToolContextAttribute](EditorTools.EditorToolContextAttribute.md) | Registers an EditorToolContext as either a global context or a Component context for a specific target type. |
| [EditorUserBuildSettings](EditorUserBuildSettings.md) | User build settings for the Editor |
| [EditorUserSettings](EditorUserSettings.md) | Class for accessing and modifying Editor user settings related to version control and asset import. |
| [EditorUtility](EditorUtility.md) | Editor utility functions. |
| [EditorWindow](EditorWindow.md) | Derive from this class to create a custom Editor window. |
| [EditorWindowTitleAttribute](EditorWindowTitleAttribute.md) | Use this class to set title text and icon for an Editor window. |
| [EmbedRequest](PackageManager.Requests.EmbedRequest.md) | Represents an asynchronous request to embed a package inside a project. |
| [EndNameEditAction](ProjectWindowCallback.EndNameEditAction.md) | Base class to implement callbacks to be used when creating assets via the project window. You can extend the EndNameEditAction and write your own callback. |
| [EngineDiagnosticsSettings](EngineDiagnostics.EngineDiagnosticsSettings.md) | Engine diagnostics data collection settings. |
| [EntitlementGroupInfo](Experimental.Licensing.EntitlementGroupInfo.md) | Data structure for entitlement group information (often synonymous with a license file), accessed through EntitlementInfo. |
| [EntitlementInfo](Experimental.Licensing.EntitlementInfo.md) | Data structure for an individual entitlement, the results of a call to LicensingUtility.HasEntitlementsExtended. |
| [EnumFlagsField](UIElements.EnumFlagsField.md) | Makes a dropdown for switching between enum flag values that are marked with the Flags attribute. |
| [Error](PackageManager.Error.md) | Contains information about errors that occur during Package Manager operations, including the error message and error code. |
| [Events](PackageManager.Events.md) | An interface for accessing the package manager events. Use these events to monitor package changes in your Unity project. |
| [EventService](MPE.EventService.md) | The EventService is a singleton implementation of a ChannelClient that runs on all instances of Unity. It is connected to the "events" channel and allows a Unity instance to send JSON messages to other EventServices in external process, or other instances of Unity. |
| [FBXMaterialDescriptionPreprocessor](AssetImporters.FBXMaterialDescriptionPreprocessor.md) | This is a default implementation for AssetPostProcessor.OnPreprocessMaterialDescription, this implementation converts material descriptions imported from FBX assets into materials for the internal rendering pipeline. |
| [FilePathAttribute](FilePathAttribute.md) | An attribute that specifies a file location relative to the Project folder or Unity's preferences folder. Additional resources: Location. |
| [FileUtil](FileUtil.md) | Lets you do move, copy, delete operations over files or directories. |
| [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md) | Tell the shader system which shader keywords to include or remove from the build, based on the data field underneath. |
| [FrameDataView](Profiling.FrameDataView.md) | Base funtionality for accessing the Profiler data. |
| [FreehandSelector](Experimental.GraphView.FreehandSelector.md) | Freehand selection tool. |
| [FuzzySearch](Search.FuzzySearch.md) | Provides a method to match query text using a fuzzy search algorithm. |
| [GameObjectRecorder](Animations.GameObjectRecorder.md) | Records the changing properties of a GameObject as the Scene runs and saves the information into an AnimationClip. |
| [GameObjectToolContext](EditorTools.GameObjectToolContext.md) | This class represents the default context for manipulation tools. When GameObjectToolContext is active, manipulation tools affect the transform property of GameObjects in the SceneView Selection. |
| [GameObjectUtility](GameObjectUtility.md) | GameObject utility functions. |
| [GenericMenu](GenericMenu.md) | GenericMenu lets you create custom context menus and dropdown menus. |
| [GitInfo](PackageManager.GitInfo.md) | Identifies a specific revision for a Git package using a Git commit hash. |
| [GizmoInfo](GizmoInfo.md) | GizmoInfo contains information about the Scene View gizmo and icon for a component type. |
| [GizmoUtility](GizmoUtility.md) | A static class for interacting with the Scene View icons and gizmos for types. |
| [GradientField](UIElements.GradientField.md) | Makes a field for editing an Gradient. For more information, refer to UXML element GradientField. |
| [GraphElement](Experimental.GraphView.GraphElement.md) | Base class for main GraphView VisualElements. |
| [GraphElementScopeExtensions](Experimental.GraphView.GraphElementScopeExtensions.md) | Set of extension methods useful for Scope. |
| [GraphicsAPIConstraintAttribute](ShaderKeywordFilter.GraphicsAPIConstraintAttribute.md) | Enable or disable shader keyword filter attributes based on the graphics API. |
| [GraphicsSettingsInspectorUtility](Inspector.GraphicsSettingsInspectors.GraphicsSettingsInspectorUtility.md) | Utility class for GraphicsSettings page. |
| [GraphView](Experimental.GraphView.GraphView.md) | Main GraphView class. |
| [GraphViewBlackboardWindow](Experimental.GraphView.GraphViewBlackboardWindow.md) | The base class for a floating window that contains a Blackboard. |
| [GraphViewEditorWindow](Experimental.GraphView.GraphViewEditorWindow.md) | Abstract base class for an editor window that contains a GraphView. |
| [GraphViewMinimapWindow](Experimental.GraphView.GraphViewMinimapWindow.md) | A floating window containing a MiniMap. |
| [GraphViewToolWindow](Experimental.GraphView.GraphViewToolWindow.md) | Abstract base class for a GraphView tool window. |
| [GridBackground](Experimental.GraphView.GridBackground.md) | Default GraphView background. |
| [GridPalette](GridPalette.md) | GridPalette stores settings for Palette assets when shown in the Palette window. |
| [Group](Experimental.GraphView.Group.md) | Allows interactive insertion of elements in a named scope. |
| [GUIDrawer](GUIDrawer.md) | Base class for PropertyDrawer and DecoratorDrawer. |
| [Handles](Handles.md) | Custom 3D GUI controls and drawing in the Scene view. |
| [HandleUtility](HandleUtility.md) | Helper functions for Scene View style 3D GUI. |
| [Help](Help.md) | Helper class to access Unity documentation. |
| [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md) | Provides access to the Profiler data for a specific frame and thread. |
| [Highlighter](Highlighter.md) | Use this class to highlight elements in the editor for use in in-editor tutorials and similar. |
| [HyperLinkClickedEventArgs](HyperLinkClickedEventArgs.md) | Arguments for the event EditorGUI.hyperLinkClicked. |
| [IconBadge](Experimental.GraphView.IconBadge.md) | A rectangular badge, usually attached to another visual element. |
| [IHVImageFormatImporter](IHVImageFormatImporter.md) | Use IHVImageFormatImporter to modify Texture2D import settings for Textures in IHV (Independent Hardware Vendor) formats from Editor scripts. These formats allow you to import raw texture data and bypass Unity's texture importer, allowing pixel data which might be compressed by an external tool to be converted to a Texture. IHVImageFormatImporter supports the following file formats: .pvr.astc.ktx.dds |
| [IMGUIOverlay](Overlays.IMGUIOverlay.md) | IMGUIOverlay is an implementation of Overlay that provides a IMGUIContainer. |
| [ImportLog](AssetImporters.ImportLog.md) | Container class that holds the collection of logs generated by an importer during the import process. |
| [InitializeOnEnterPlayModeAttribute](InitializeOnEnterPlayModeAttribute.md) | Allow an editor class method to be initialized when Unity enters Play Mode. |
| [InitializeOnLoadAttribute](InitializeOnLoadAttribute.md) | Allows you to initialize an Editor class when Unity loads, and when your scripts are recompiled. |
| [InitializeOnLoadMethodAttribute](InitializeOnLoadMethodAttribute.md) | Allow an editor class method to be initialized when Unity loads without action from the user. |
| [InputExtraction](LightTransport.InputExtraction.md) | Provides methods for extracting scene data and populating integration worlds for use in light transport calculations. |
| [InSceneAssetUtility](InSceneAssetUtility.md) | Provides methods related to in-scene assets. |
| [InspectorElement](UIElements.InspectorElement.md) | Create a VisualElement inspector from a SerializedObject. |
| [InstantiationResult](SceneTemplate.InstantiationResult.md) | A class that holds the data created when a SceneTemplateAsset is instantiated. |
| [IntegrationContext](LightTransport.IntegrationContext.md) | Container for integration-specific data and state shared across multiple light transport calculations. |
| [iOSDeviceRequirement](iOSDeviceRequirement.md) | A device requirement description used for configuration of App Slicing. |
| [ItemSelectors](Search.ItemSelectors.md) | Utility class to generate search column with item selectors. |
| [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md) | A class for a compound handle to edit multiaxial angular motion limits in the Scene view. |
| [L10n](L10n.md) | Class for text localization. |
| [LayerField](UIElements.LayerField.md) | A LayerField editor. For more information, refer to UXML element LayerField. |
| [LayerMaskField](UIElements.LayerMaskField.md) | A LayerMaskField editor. For more information, refer to UXML element LayerMaskField. |
| [LicensingUtility](Experimental.Licensing.LicensingUtility.md) | Use the Licensing Utility class to request user permissions. User permissions are referred to as entitlements, which are simple strings, ie. "com.unity.editor.ui". |
| [LightDescription](AssetImporters.LightDescription.md) | Represents light information from an imported file. |
| [LightEditor](LightEditor.md) | The class used to render the Light Editor when a Light is selected in the Unity Editor. |
| [LightingDataAsset](LightingDataAsset.md) | The lighting data asset used by the active Scene. |
| [LightingExplorerTab](LightingExplorerTab.md) | Create custom tabs for the Lighting Explorer. |
| [LightingExplorerTableColumn](LightingExplorerTableColumn.md) | This is used when defining how a column should look and behave in the Lighting Explorer. |
| [LightingWindowEnvironmentSection](LightingWindowEnvironmentSection.md) | Base class for the Inspector that overrides the Environment section of the Lighting window. |
| [LightingWindowTab](LightingWindowTab.md) | Base class to add custom tabs to the Lighting window. |
| [LightmapEditorSettings](LightmapEditorSettings.md) | This class is now obsolete. Use LightingSettings. |
| [LightmapParameters](LightmapParameters.md) | Configures how Unity bakes lighting and can be assigned to a LightingSettings instance or asset. |
| [Lightmapping](Lightmapping.md) | Allows to control the lightmapping job. |
| [Lightmapping](Experimental.Lightmapping.md) | Experimental lightmapping features. |
| [ListRequest](PackageManager.Requests.ListRequest.md) | Represents an asynchronous request to list the packages in the project. |
| [LocalizationAttribute](LocalizationAttribute.md) | An attribute to the assembly for Localization. |
| [LocalizationGroup](LocalizationGroup.md) | This provides an auto dispose Localization system. This can be called recursively. |
| [LODUtility](LODUtility.md) | LOD Utility Helpers. |
| [MainStage](SceneManagement.MainStage.md) | The Main Stage contains all the currently open regular Scenes and is always available. |
| [MainToolbar](Toolbars.MainToolbar.md) | Interface for the main toolbar of the Unity Editor. |
| [MainToolbarButton](Toolbars.MainToolbarButton.md) | Describes the content and behaviour of a button element for the main toolbar. |
| [MainToolbarDropdown](Toolbars.MainToolbarDropdown.md) | Describes the content and behaviour of a dropdown element for the main toolbar. |
| [MainToolbarElement](Toolbars.MainToolbarElement.md) | Describes the content and behaviour of a main toolbar element. |
| [MainToolbarElementAttribute](Toolbars.MainToolbarElementAttribute.md) | Registers a static method you can use to extend the main toolbar with custom UI elements. |
| [MainToolbarLabel](Toolbars.MainToolbarLabel.md) | A label element for the main toolbar. |
| [MainToolbarSlider](Toolbars.MainToolbarSlider.md) | A slider element for the main toolbar. |
| [MainToolbarToggle](Toolbars.MainToolbarToggle.md) | Describes the content and behaviour of a toggle element for the main toolbar. |
| [ManagedDebugger](Scripting.ManagedDebugger.md) | Representation of managed debugger in UnityEditor. |
| [Mask64Field](UIElements.Mask64Field.md) | Make a field for 64-bit masks. |
| [MaskField](UIElements.MaskField.md) | The MaskField is an Editor-only control that lets users select one or more options from a list of options. For more information, refer to UXML element MaskField. |
| [MaterialDescription](AssetImporters.MaterialDescription.md) | Contains a set of typed properties for describing a texture input of a MaterialDescription. |
| [MaterialEditor](MaterialEditor.md) | The Unity Material Editor. |
| [MaterialEditorExtensions](MaterialEditorExtensions.md) | Extension methods for the Material asset type in the editor. |
| [MaterialProperty](MaterialProperty.md) | Describes information and value of a single shader property. |
| [MaterialPropertyDrawer](MaterialPropertyDrawer.md) | Base class to derive custom material property drawers from. |
| [MaterialSettingsCallbackAttribute](SpeedTree.Importer.MaterialSettingsCallbackAttribute.md) | This attribute is used as a callback to set SRP specific properties from the importer. |
| [MediaEncoder](Media.MediaEncoder.md) | Encodes images and audio samples into an audio or movie file. |
| [Menu](Menu.md) | Provides methods to manipulate a menu item. |
| [MenuCommand](MenuCommand.md) | Used to extract the context for a MenuItem. |
| [MenuItem](MenuItem.md) | The MenuItem attribute allows you to add menu items to the main menu and Inspector window context menus. |
| [MeshLodUtility](MeshLodUtility.md) | Utility methods and properties related to Mesh LOD creation and management. |
| [MeshPreview](MeshPreview.md) | Use this class to render an interactive preview of a mesh. |
| [MeshUtility](MeshUtility.md) | Various utilities for mesh manipulation. |
| [Message](VersionControl.Message.md) | Messages from the version control system. |
| [MiniMap](Experimental.GraphView.MiniMap.md) | MiniMap. |
| [ModelImporter](ModelImporter.md) | Model importer lets you modify model import settings from editor scripts. |
| [ModelImporterClipAnimation](ModelImporterClipAnimation.md) | Animation clips to split animation into. |
| [MonoImporter](MonoImporter.md) | Represents a C# script in the project. |
| [MonoScript](MonoScript.md) | Representation of Script assets. |
| [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md) | The MultiColumnHeader is a general purpose class that e.g can be used with the TreeView to create multi-column tree views and list views. |
| [MultiColumnHeaderState](IMGUI.Controls.MultiColumnHeaderState.md) | State used by the MultiColumnHeader. |
| [NavMeshBuilder](AI.NavMeshBuilder.md) | Navigation mesh builder interface. |
| [NavMeshEditorHelpers](AI.NavMeshEditorHelpers.md) | NavMesh utility functionality effective only in the Editor. |
| [NavMeshVisualizationSettings](AI.NavMeshVisualizationSettings.md) | Represents the visualization state of the navigation debug graphics. |
| [Node](Experimental.GraphView.Node.md) | Main GraphView node class. |
| [ObjectChangeEvents](ObjectChangeEvents.md) | Exposes events that allow you to track undoable changes to objects in the editor. |
| [ObjectFactory](ObjectFactory.md) | Use the DefaultObject to create a new UnityEngine.Object in the editor. |
| [ObjectField](Search.ObjectField.md) | Object field used with the advanced search picker. |
| [ObjectField](UIElements.ObjectField.md) | Makes a field to receive any object type. For more information, refer to UXML element ObjectField. |
| [ObjectIndexer](Search.ObjectIndexer.md) | A specialized SearchIndexer which provides methods to index a Unity Object from custom indexers. |
| [ObjectNames](ObjectNames.md) | Helper class for constructing displayable names for objects. |
| [ObjectOverride](SceneManagement.ObjectOverride.md) | Class with information about an object on a Prefab instance with overridden properties. |
| [ObjectPreview](ObjectPreview.md) | Base Class to derive from when creating Custom Previews. |
| [ObjectSelectorEngineAttribute](SearchService.ObjectSelectorEngineAttribute.md) | Use this class attribute to register ObjectSelector search engines automatically. Search engines with this attribute must implement the IObjectSelectorEngine interface. |
| [ObjectSelectorSearch](SearchService.ObjectSelectorSearch.md) | Use this API to select objects. Engines for this type of search implement the IObjectSelectorEngine interface. |
| [ObjectSelectorSearchContext](SearchService.ObjectSelectorSearchContext.md) | A search context implementation for ObjectSelector search engines. All methods that are called on an ObjectSelector search engine, and expect a ISearchContext, receive an object of this type. |
| [OnInspectorGUIContext](TerrainTools.OnInspectorGUIContext.md) | The context for drawing IMGUI elements pertaining to terrain tools brushes. |
| [OnOpenAssetAttribute](Callbacks.OnOpenAssetAttribute.md) | Invokes a static callback method when the Unity Editor attempts to open an asset. |
| [Overlay](Overlays.Overlay.md) | Overlays are persistent and customizable panels and toolbars that are available within Editor Windows. Use Overlays to expose actions and tool options in a convenient and user-controllable way. |
| [OverlayAttribute](Overlays.OverlayAttribute.md) | Attribute used to register a class as an overlay. |
| [OverlayCanvas](Overlays.OverlayCanvas.md) | OverlayCanvas is a container for collections of Overlays. |
| [OverlayToolbar](Overlays.OverlayToolbar.md) | Base class for toolbar elements intended to be drawn in an Overlay. |
| [PackageCollection](PackageManager.PackageCollection.md) | A collection class that represents all packages in a Unity project, providing enumeration and error handling capabilities for package management operations. |
| [PackageInfo](PackageManager.PackageInfo.md) | Structure describing a Unity package. |
| [PackageManagerExtensions](PackageManager.UI.PackageManagerExtensions.md) | This method allows you to add a custom extension to the package manager, enabling it to enhance or modify package management behavior. |
| [PackageRegistrationEventArgs](PackageManager.PackageRegistrationEventArgs.md) | Provides information about package registration changes that occur during Package Manager operations. |
| [PackedAssets](Build.Reporting.PackedAssets.md) | An extension to the BuildReport class that tracks how Assets contribute to the size of the build. |
| [Packer](Sprites.Packer.md) | Sprite Packer helpers. |
| [PackerJob](Sprites.PackerJob.md) | Current Sprite Packer job definition. |
| [PackOperationResult](PackageManager.PackOperationResult.md) | Information containing the result of a package packing operation. This information includes the path to the generated tarball file. |
| [PackRequest](PackageManager.Requests.PackRequest.md) | Represents an asynchronous request to pack a package folder. |
| [PaintDetailsToolUtility](TerrainTools.PaintDetailsToolUtility.md) | Provides utility methods for painting details. |
| [PaintTreesDetailsContext](TerrainTools.PaintTreesDetailsContext.md) | Represents a context object for information used when scattering trees and detail objects across terrains. |
| [ParsedQuery<T0,T1>](Search.ParsedQuery_2.md) | Provides methods to define an operation that can be used to filter a data set. |
| [ParsedQuery<T0>](Search.ParsedQuery_1.md) | Provides methods to define an operation that can be used to filter a data set. |
| [PhysicsDebugWindow](PhysicsDebugWindow.md) | Displays the Physics Debug Visualization options.The Physics Debug Visualization is only displayed if this window is visible.Additional resources: PhysicsVisualizationSettings. |
| [PhysicsVisualizationSettings](PhysicsVisualizationSettings.md) | This class contains the settings controlling the Physics Debug Visualization. |
| [Pill](Experimental.GraphView.Pill.md) | The Pill class includes methods for creating and managing a VisualElement that resembles a capsule. The Pill class includes text, an icon, and two optional child VisualElements: one to the left of the pill, and one to the right of the pill. |
| [PivotManager](PivotManager.md) | Manages pivot mode, rotation, and other configurable settings of editor pivots. |
| [Placemat](Experimental.GraphView.Placemat.md) | Allows interactive manipulation of elements (drag, hide) over a virtual placemat. |
| [PlacematContainer](Experimental.GraphView.PlacematContainer.md) | The GraphView layer for placemats. |
| [PlatformIcon](PlatformIcon.md) | Icon slot container. |
| [PlatformIconKind](PlatformIconKind.md) | Icon kind wrapper. |
| [PlayableOutputEditorExtensions](Playables.PlayableOutputEditorExtensions.md) | Editor extensions for all types that implement IPlayableOutput. |
| [PlayerBuildInterface](Build.Player.PlayerBuildInterface.md) | Low level interface for building scripts for Unity. |
| [PlayerConnectionGUI](Networking.PlayerConnection.PlayerConnectionGUI.md) | This class contains methods to draw IMGUI Editor UI that relates to the Player Connection. |
| [PlayerConnectionGUILayout](Networking.PlayerConnection.PlayerConnectionGUILayout.md) | This class contains methods to draw and automatically layout IMGUI Editor UI that relates to the Player Connection. |
| [PlayerConnectionGUIUtility](Networking.PlayerConnection.PlayerConnectionGUIUtility.md) | Miscellaneous helper methods for PlayerConnectionGUI. |
| [PlayerSettings](PlayerSettings.md) | Use Player settings to define how Unity builds and displays your final application. |
| [PlayModeWindow](PlayModeWindow.md) | Class containing methods to interact with the selected Unity PlayModeView (GameView, Simulator). |
| [Plugin](VersionControl.Plugin.md) | The plug-in class describes the currently active version control plug-in and its configuration options. |
| [PluginImporter](PluginImporter.md) | Represents a plugin importer. |
| [PopupWindow](PopupWindow.md) | Class used to display popup windows that inherit from PopupWindowContent. |
| [PopupWindowContent](PopupWindowContent.md) | Class used to implement content for a popup window. |
| [Port](Experimental.GraphView.Port.md) | GraphView Port class. |
| [PortSource<T0>](Experimental.GraphView.PortSource_1.md) | Port source. |
| [PostProcessBuildAttribute](Callbacks.PostProcessBuildAttribute.md) | Add this attribute to a method to get a notification just after building the player. |
| [PostProcessSceneAttribute](Callbacks.PostProcessSceneAttribute.md) | Add this attribute to a method to get a notification just after building the Scene. |
| [PrefabOverride](SceneManagement.PrefabOverride.md) | Class with information about a given override on a Prefab instance. |
| [PrefabReplacingSettings](PrefabReplacingSettings.md) | Settings controlling the behavior of PrefabUtility.ReplacePrefabAssetOfPrefabInstance. |
| [PrefabStage](SceneManagement.PrefabStage.md) | The PrefabStage class represents an editing context for Prefab Assets. |
| [PrefabStageUtility](SceneManagement.PrefabStageUtility.md) | Utility methods related to Prefab stages. |
| [PrefabUtility](PrefabUtility.md) | Utility class for any Prefab related operations. |
| [PreloadInfo](Build.Content.PreloadInfo.md) | Container for holding a list of preload objects for a Scene to be built. |
| [Preset](Presets.Preset.md) | A Preset contains default values for an Object. |
| [PresetSelector](Presets.PresetSelector.md) | This class implements a modal window that selects a Preset asset from the Project. |
| [PreviewSceneStage](SceneManagement.PreviewSceneStage.md) | The PreviewSceneStage class represents an editing context based on a single preview Scene. |
| [PrimitiveBoundsHandle](IMGUI.Controls.PrimitiveBoundsHandle.md) | Base class for a compound handle to edit a bounding volume in the Scene view. |
| [ProcessService](MPE.ProcessService.md) | \*This is an experimental feature.\* The ProcessService allows you to start slave instance of UnityEditor, opened to the same Project as the master instance, with a specific RoleProviderAttribute. |
| [ProfilerEditorUtility](Profiling.ProfilerEditorUtility.md) | A Utility class for Profiler tooling in the Unity Editor. |
| [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md) | Represents a Profiler module in the Profiler window. |
| [ProfilerModuleMetadataAttribute](Unity.Profiling.Editor.ProfilerModuleMetadataAttribute.md) | Provides metadata related to a ProfilerModule, such as its name and icon path. |
| [ProfilerModuleViewController](Unity.Profiling.Editor.ProfilerModuleViewController.md) | Provides a single view of content for a ProfilerModule displayed in the Profiler window. |
| [ProfilerTimeSampleSelection](Profiling.ProfilerTimeSampleSelection.md) | An object describing a selection made in a frame time sample based Profiler module. |
| [ProfilerWindow](ProfilerWindow.md) | Use the ProfilerWindow class for interactions with the Profiler Window such as checking which frame it currently shows and controlling the selected Profiler sample in the CPU or GPU Usage Modules. |
| [Progress](Progress.md) | The Progress utility class reports the progress of asynchronous tasks to Unity. |
| [ProjectBindDrawer](Connect.ProjectBindDrawer.md) | A container that fetches the UIElements that draw the Project Binding UI, and subscribes to its events. |
| [ProjectSearch](SearchService.ProjectSearch.md) | Use this API to perform searches in the Project. Engines for this type of search implement the IProjectSearchEngine interface. |
| [ProjectSearchContext](SearchService.ProjectSearchContext.md) | A search context implementation for Project search engines. All methods that are called on a Project search engine, and expect a ISearchContext, receive an object of this type. |
| [ProjectSearchEngineAttribute](SearchService.ProjectSearchEngineAttribute.md) | A class attribute that registers Project search engines automatically. Search engines with this attribute must implement the IProjectSearchEngine interface. |
| [PropertyDatabase](Search.PropertyDatabase.md) | The PropertyDatabase is a system that can store, in a thread-safe manner, properties of different kinds into a single file that we call a property database. |
| [PropertyDrawer](PropertyDrawer.md) | Base class to derive custom property drawers from. Use this to create custom drawers for your own Serializable classes or for script variables with custom PropertyAttributes. |
| [PropertyField](UIElements.PropertyField.md) | A SerializedProperty wrapper VisualElement that, on Bind(), will generate the correct field elements with the correct binding paths. For more information, refer to UXML element PropertyField. |
| [PropertyModification](PropertyModification.md) | Defines a single modified property. |
| [Provider](VersionControl.Provider.md) | This class provides access to the version control API. |
| [ProviderSettingsEditor](AdaptivePerformance.Editor.ProviderSettingsEditor.md) | This is a custom Editor base for Provider Settings. It displays provider general settings and you can use it to extend provider settings editors to display custom provider settings. |
| [PurchasingSettings](Purchasing.PurchasingSettings.md) | Editor API for the Unity Services editor feature. Normally Purchasing is enabled from the Services window, but if writing your own editor extension, this API can be used. |
| [QueryBlock](Search.QueryBlock.md) | A query block is the visual element of a query node in a query. |
| [QueryEngine](Search.QueryEngine.md) | A QueryEngine defines how to build a query from an input string. It can be customized to support custom filters and operators. Default query engine of type object. |
| [QueryEngine<T0>](Search.QueryEngine_1.md) | A QueryEngine defines how to build a query from an input string. It can be customized to support custom filters and operators. |
| [QueryEngineFilterAttribute](Search.QueryEngineFilterAttribute.md) | Base attribute class used to define a custom filter on a QueryEngine. All filter types supported by QueryEngine.AddFilter are supported by this attribute. |
| [QueryEngineParameterTransformerAttribute](Search.QueryEngineParameterTransformerAttribute.md) | Base attribute class that defines a custom parameter transformer function. |
| [QueryError](Search.QueryError.md) | A QueryError holds the definition of a query parsing error. |
| [QueryGraph](Search.QueryGraph.md) | Class that represents a query graph. |
| [QueryListBlock](Search.QueryListBlock.md) | A query list block represents a special query block that will list a set of value for a given filter. |
| [QueryListBlockAttribute](Search.QueryListBlockAttribute.md) | This attribute can be used on a class deriving from QueryListBlock to display in query builder mode a special block that will propose a fixed set of values when clicked. |
| [RadeonRaysContext](LightTransport.RadeonRaysContext.md) | RadeonRaysContext implements the IDeviceContext interface. It uses the RadeonRays SDK for ray-triangle intersection testing and the OpenCL 1.2 API for computations. |
| [RadeonRaysProbeIntegrator](LightTransport.RadeonRaysProbeIntegrator.md) | RadeonRays-based light probe integrator. |
| [RadeonRaysProbePostProcessor](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.md) | RadeonRaysProbePostProcessor is a post processor for light probes. It provides common operations for light probes encoded as SphericalHarmonicsL2. Operations include radiance to irradiance conversion, conversion to the format expected by Unity for rendering (refer to IProbePostProcessor.ConvertToUnityFormat), addition, and scaling. |
| [RadeonRaysWorld](LightTransport.RadeonRaysWorld.md) | RadeonRays integration world. |
| [RawFrameDataView](Profiling.RawFrameDataView.md) | Provides access to the Profiler data for a specific frame and thread. |
| [RectangleSelector](Experimental.GraphView.RectangleSelector.md) | Rectangle selection box manipulator. |
| [RectUtils](Experimental.GraphView.RectUtils.md) | Utilities for rectangle selections. |
| [ReferenceContext](LightTransport.ReferenceContext.md) | The ReferenceContext implements the IDeviceContext interface. |
| [ReferenceProbePostProcessor](LightTransport.PostProcessing.ReferenceProbePostProcessor.md) | ReferenceProbePostProcessor is a post processor for light probes. The ReferenceProbePostProcessor implements the IProbePostProcessor interface. |
| [RegistryInfo](PackageManager.RegistryInfo.md) | Contains information about the package registry from which a package was installed, including the registry name and URL. |
| [RemovedComponent](SceneManagement.RemovedComponent.md) | Class with information about a component that has been removed from a Prefab instance. |
| [RemovedGameObject](SceneManagement.RemovedGameObject.md) | Class with information about a GameObject that has been removed from a Prefab instance. |
| [RemoveIfAttribute](ShaderKeywordFilter.RemoveIfAttribute.md) | Remove the specified shader keywords from the build if the data field matches the condition. |
| [RemoveIfNotAttribute](ShaderKeywordFilter.RemoveIfNotAttribute.md) | Remove the specified shader keywords from the build if the data field doesn't match the condition. |
| [RemoveOrSelectAttribute](ShaderKeywordFilter.RemoveOrSelectAttribute.md) | Either remove or include the specified shader keywords in the build, depending on the data field underneath. |
| [RemoveRequest](PackageManager.Requests.RemoveRequest.md) | Represents an asynchronous request to remove a package from the project. |
| [RenderingLayerMaskField](UIElements.RenderingLayerMaskField.md) | Drawer for RenderingLayerMask. |
| [RenderingLayersLimitSettings](Rendering.RenderingLayersLimitSettings.md) | Define a number of supported Rendering Layers on the Render Pipeline. |
| [RenderPipelineEditorUtility](Rendering.RenderPipelineEditorUtility.md) | Helper class that contains a utility function on ScriptableRenderPipeline for Editor. |
| [RenderPipelineGraphicsSettingsEditorUtility](Rendering.RenderPipelineGraphicsSettingsEditorUtility.md) | Helper class that contains a utility function on IRenderPipelineGraphicsSettings for Editor. |
| [RepositoryInfo](PackageManager.RepositoryInfo.md) | Information about a repository that contains the source code of a package, including the repository type and URL. |
| [Request](PackageManager.Requests.Request.md) | Base class for all Package Manager asynchronous operations. Use this class to track the status and results of package operations, such as adding, removing, or updating packages. |
| [Request<T0>](PackageManager.Requests.Request_1.md) | Tracks the state of an asynchronous Unity Package Manager (Upm) server operation that returns a non-empty response. |
| [ReserveModifiersAttribute](ShortcutManagement.ReserveModifiersAttribute.md) | Provides an attribute that reserves one or multiple modifiers for a specific shortcut. |
| [ResetToEditorDefaultsRequest](PackageManager.Requests.ResetToEditorDefaultsRequest.md) | Represents an asynchronous request to reset the project packages to the current Editor default configuration. |
| [ResizableElement](Experimental.GraphView.ResizableElement.md) | Instantiates a [ResizableElement] that you add as a child of the [VisualElement] that you want to resize. |
| [Resizer](Experimental.GraphView.Resizer.md) | Resizer manipulator element. |
| [ResponseFileData](Compilation.ResponseFileData.md) | Data class used for storing parsed response file data. |
| [RoleProviderAttribute](MPE.RoleProviderAttribute.md) | An attribute used to decorate function that defines how a slave process can interact with a main instance of Unity. |
| [RunAfterAssemblyAttribute](Callbacks.RunAfterAssemblyAttribute.md) | Add this attribute to a callback method to mark that this callback must be run after any callbacks that are part of the specified assembly. |
| [RunAfterClassAttribute](Callbacks.RunAfterClassAttribute.md) | Add this attribute to a callback method to mark that this callback must be run after any callbacks that are part of the specified class. |
| [RunAfterPackageAttribute](Callbacks.RunAfterPackageAttribute.md) | Add this attribute to a callback method to mark that this callback must be run after any callbacks that are part of the specified package. |
| [RunBeforeAssemblyAttribute](Callbacks.RunBeforeAssemblyAttribute.md) | Add this attribute to a callback method to indicate that this callback must be run before any callbacks that are part of the specified assembly. |
| [RunBeforeClassAttribute](Callbacks.RunBeforeClassAttribute.md) | Add this attribute to a callback method to mark that this callback must be run before any callbacks that are part of the specified class. |
| [RunBeforePackageAttribute](Callbacks.RunBeforePackageAttribute.md) | Add this attribute to a callback method to mark that this callback must be run before any callbacks that are part of the specified package. |
| [SaveData](Overlays.SaveData.md) | A serializable storage for the state of an Overlay. |
| [SceneAsset](SceneAsset.md) | SceneAsset is used to reference Scene objects in the Editor. |
| [SceneBundleInfo](Build.Content.SceneBundleInfo.md) | Container for holding asset loading information for a streamed Scene AssetBundle to be built. |
| [SceneCullingMasks](SceneManagement.SceneCullingMasks.md) | Masks that control what kind of Scene views and Game views Unity should render a GameObject in. |
| [SceneLoadInfo](Build.Content.SceneLoadInfo.md) | Container for holding preload information for a given serialized Scene in an AssetBundle. |
| [SceneQueryEngineFilterAttribute](Search.Providers.SceneQueryEngineFilterAttribute.md) | Custom attribute is used to customize the search engine used by the scene search provider. |
| [SceneQueryEngineParameterTransformerAttribute](Search.Providers.SceneQueryEngineParameterTransformerAttribute.md) | Attribute class that defines a custom parameter transformer function applied for a query running in a scene provider defined by a scene custom filter using SceneQueryEngineFilterAttribute. |
| [SceneSearch](SearchService.SceneSearch.md) | Use this API to perform searches in the Scene. Engines for this type of search implement the SearchService.ISceneSearchEngine interface. |
| [SceneSearchContext](SearchService.SceneSearchContext.md) | A search context implementation for Scene search engines. All methods that are called on a Scene search engine, and expect a ISearchContext, receive an object of this type. |
| [SceneSearchEngineAttribute](SearchService.SceneSearchEngineAttribute.md) | A class attribute that registers Scene search engines automatically. Search engines with this attribute must implement the SearchService.ISceneSearchEngine interface. |
| [SceneSetup](SceneManagement.SceneSetup.md) | The setup information for a Scene in the SceneManager. This cannot be used in Play Mode. |
| [ScenesUsingAssets](Build.Reporting.ScenesUsingAssets.md) | An extension to the BuildReport class that tracks which scenes in the build have references to a specific asset in the build. |
| [SceneTemplateAsset](SceneTemplate.SceneTemplateAsset.md) | An Asset that stores everything required to instantiate a new Scene from a templated Scene. |
| [SceneTemplatePipelineAdapter](SceneTemplate.SceneTemplatePipelineAdapter.md) | An adapter that implements all the functions of ISceneTemplatePipeline for easier usage. Use it to partially override a ISceneTemplatePipeline. |
| [SceneTemplateService](SceneTemplate.SceneTemplateService.md) | A utility class that manages SceneTemplateAsset instantiation. |
| [SceneView](SceneView.md) | Use this class to manage SceneView settings, change the SceneView camera properties, subscribe to events, call SceneView methods, and render open scenes. |
| [SceneViewCameraWindow](SceneViewCameraWindow.md) | Use this class to instantiate a SceneViewCameraWindow window. |
| [SceneVisibilityManager](SceneVisibilityManager.md) | Manages Scene Visibility in the editor. |
| [Scope](Experimental.GraphView.Scope.md) | This class allows for nodes to be grouped into a common area, or Scope. This class includes methods that automatically resize and position the Scope to encompass the group of nodes. |
| [ScriptableBakedReflectionSystem](Experimental.Rendering.ScriptableBakedReflectionSystem.md) | Empty implementation of IScriptableBakedReflectionSystem. |
| [ScriptableBakedReflectionSystemSettings](Experimental.Rendering.ScriptableBakedReflectionSystemSettings.md) | Global settings for the scriptable baked reflection system. |
| [ScriptablePacker](U2D.ScriptablePacker.md) | ScriptablePacker Interface. Provides a custom implementation to pack sprites into textures. This is the Scriptable Packer interface. |
| [ScriptableSingleton<T0>](ScriptableSingleton_1.md) | Generic class for storing Editor state. |
| [ScriptableWizard](ScriptableWizard.md) | Derive from this class to create an editor wizard. |
| [ScriptCompilerOptions](Compilation.ScriptCompilerOptions.md) | Compiler options passed to the script compiler. |
| [ScriptedImporter](AssetImporters.ScriptedImporter.md) | Abstract base class for custom Asset importers. |
| [ScriptedImporterAttribute](AssetImporters.ScriptedImporterAttribute.md) | Class attribute used to register a custom asset importer derived from ScriptedImporter with Unity's Asset import pipeline. |
| [ScriptedImporterEditor](AssetImporters.ScriptedImporterEditor.md) | Default editor for source assets handled by Scripted Importers. |
| [SearchAction](Search.SearchAction.md) | Defines an action that can be applied on a SearchItem of a specific search provider type. |
| [SearchActionsProviderAttribute](Search.SearchActionsProviderAttribute.md) | Attribute used to declare a static method that defines new actions for specific search providers. |
| [SearchColumn](Search.SearchColumn.md) | Search columns are used to display additional information in the Search Table view. |
| [SearchColumnProviderAttribute](Search.SearchColumnProviderAttribute.md) | The search column provider attribute is used to define new formats for a given column. |
| [SearchContext](Search.SearchContext.md) | The search context includes all the data necessary to perform a query. It allows the full customization of how a query may be performed. |
| [SearchExpression](Search.SearchExpression.md) | Search expressions allow you to add to the search query language to express complex queries that cross-reference multiple providers, for example, to search for all objects in a scene that use a shader that doesn’t compile.Search expressions can be chained together to transform or perform set manipulations on Search Items.The manual contains example on How to use Search Expression . |
| [SearchExpressionEvaluatorAttribute](Search.SearchExpressionEvaluatorAttribute.md) | Attribute used to register new SearchExpressionEvaluator. This will allow to use new function in SearchExpression. As a side note all builtin evaluators (count{}, select{}, ...) are defined using this attribute. |
| [SearchExpressionEvaluatorSignatureOverloadAttribute](Search.SearchExpressionEvaluatorSignatureOverloadAttribute.md) | Allows user to add more function signature overload to a SearchExpressionEvaluatorAttribute. |
| [SearchField](IMGUI.Controls.SearchField.md) | The SearchField control creates a text field for a user to input text that can be used for searching. |
| [SearchFieldBase<T0,T1>](UIElements.SearchFieldBase_2.md) | The base class for a search field. |
| [SearchIndexer](Search.SearchIndexer.md) | Base class for a document Indexer which provides methods for retrieving a document given a specific pattern in roughly log(n). This allows you to search a large index more quickly. |
| [SearchItem](Search.SearchItem.md) | Search items are returned by the search provider to show to the user after a search is performed. The search item holds all the data that is used to sort and present the search results. Some members of a SearchItem can be specified in an asynchronous callback (see SearchItem.fetchThumbnail, SearchItem.fetchDescription, etc). |
| [SearchItemProviderAttribute](Search.SearchItemProviderAttribute.md) | Attribute used to declare a static method that will create a new search provider at load time. |
| [SearchMonitor](Search.SearchMonitor.md) | The search monitor is responsible to track any changes that occurs in Unity in order to update search indexes or other search data structure at runtime. |
| [SearchPropositionFlagsExtensions](Search.SearchPropositionFlagsExtensions.md) | Search proposition flags extension used to manipulate flag bits. |
| [SearchPropositionOptions](Search.SearchPropositionOptions.md) | Search proposition options are used define how search propositions are fetched and displayed. |
| [SearchProvider](Search.SearchProvider.md) | SearchProvider manages search for specific types of items and manages all fields of a SearchItem such as thumbnails, descriptions, subfilters. |
| [SearchQueryError](Search.SearchQueryError.md) | Represents a query parsing error. |
| [SearchRequest](PackageManager.Requests.SearchRequest.md) | Represents an asynchronous request to find a package. |
| [SearchSelection](Search.SearchSelection.md) | Provides methods to give readonly access to the current list of selected items in Search. |
| [SearchSelectorAttribute](Search.SearchSelectorAttribute.md) | Search selector attribute used to define how a custom value can be selected from a search item. |
| [SearchService](Search.SearchService.md) | Principal Search API to initiate searches and fetch results. |
| [SearchSettings](Search.SearchSettings.md) | Search settings give access to the user global preferences regarding Search. |
| [SearchTable](Search.SearchTable.md) | A search table configuration is used to define the columns when search results are displayed in table view. |
| [SearchTreeEntry](Experimental.GraphView.SearchTreeEntry.md) | This class describes a search tree entry. The search window displays search tree entries in the GraphView. |
| [SearchTreeGroupEntry](Experimental.GraphView.SearchTreeGroupEntry.md) | This class describes group entries in the search tree. The search tree is displayed in the search window. |
| [SearchUtils](Search.SearchUtils.md) | Provides various utility functions that are used by SearchProvider. |
| [SearchViewState](Search.SearchViewState.md) | Search view state is used to create new Search windows. See SearchService.ShowWindow. |
| [SearchWindow](Experimental.GraphView.SearchWindow.md) | This subclass displays a searchable menu of available graph nodes. |
| [SelectIfAttribute](ShaderKeywordFilter.SelectIfAttribute.md) | Include only the specified shader keywords in the build if the data field matches the condition. |
| [SelectIfNotAttribute](ShaderKeywordFilter.SelectIfNotAttribute.md) | Include only the specified shader keywords in the build if the data field doesn't match the condition. |
| [Selection](Selection.md) | Access to the selection in the editor. |
| [SelectionDragger](Experimental.GraphView.SelectionDragger.md) | Selection dragger manipulator. |
| [SelectionDropper](Experimental.GraphView.SelectionDropper.md) | Selection drag&drop manipulator. |
| [SelectOrRemoveAttribute](ShaderKeywordFilter.SelectOrRemoveAttribute.md) | Either include or remove the specified shader keywords in the build, depending on the data field underneath. |
| [SerializationInfo](Build.Content.SerializationInfo.md) | Container for holding object serialization order information for a build. |
| [SerializationUtility](SerializationUtility.md) | Utility functions related to Serialization. |
| [SerializedObject](SerializedObject.md) | SerializedObject and SerializedProperty are classes for editing serialized fields on Unity objects in a completely generic way. These classes automatically handle dirtying individual serialized fields so they will be processed by the Undo system and styled correctly for Prefab overrides when drawn in the Inspector. |
| [SerializedObjectChangeEvent](UIElements.SerializedObjectChangeEvent.md) | An event sent when any value in a SerializedObject changes |
| [SerializedProperty](SerializedProperty.md) | SerializedProperty and SerializedObject are classes for editing properties on objects in a completely generic way that automatically handles undo, multi-object editing and Prefab overrides. |
| [SerializedPropertyChangeEvent](UIElements.SerializedPropertyChangeEvent.md) | An event sent when a value in a PropertyField changes. |
| [SessionState](SessionState.md) | SessionState is a Key-Value Store intended for storing and retrieving Editor session state that should survive assembly reloading. |
| [SettingsProvider](SettingsProvider.md) | SettingsProvider is the configuration class that specifies how a Project setting or a preference should appear in the Settings or Preferences window. |
| [SettingsProviderAttribute](SettingsProviderAttribute.md) | Attribute used to register a new SettingsProvider. Use this attribute to decorate a function that returns an instance of a SettingsProvider. If the function returns null, no SettingsProvider appears in the Settings window. |
| [SettingsProviderGroupAttribute](SettingsProviderGroupAttribute.md) | Attribute used to register multiple SettingsProvider items. Use this attribute to decorate a function that returns an array of SettingsProvider instances. If the function returns null, no SettingsProvider appears in the Settings window. |
| [SettingsService](SettingsService.md) | This class provides global APIs to interact with the Settings window. |
| [ShaderData](ShaderData.md) | This class describes a shader. |
| [ShaderGUI](ShaderGUI.md) | Abstract class to derive from for defining custom GUI for shader properties and for extending the material preview. |
| [ShaderImporter](ShaderImporter.md) | Shader importer lets you modify shader import settings from Editor scripts. |
| [ShaderInclude](ShaderInclude.md) | Shader include file asset. |
| [ShaderUtil](ShaderUtil.md) | Utility methods to assist with working with shaders from the Editor. |
| [ShortcutAttribute](ShortcutManagement.ShortcutAttribute.md) | Registers a static method as the action for an action shortcut. |
| [ShortcutBaseAttribute](ShortcutManagement.ShortcutBaseAttribute.md) | Abstract base class for ShortcutAttribute and ClutchShortcutAttribute. |
| [ShortcutHandler](Experimental.GraphView.ShortcutHandler.md) | Shortcut handler. |
| [ShortcutManager](ShortcutManagement.ShortcutManager.md) | Provides access to an instance of IShortcutManager for managing shortcuts. |
| [SimulatorAdaptivePerformanceSubsystem](AdaptivePerformance.Simulator.Editor.SimulatorAdaptivePerformanceSubsystem.md) | The subsystem is used for simulating Adaptive Performance in the Editor with the Device Simulator. It is also used for Adaptive Performance tests and to simulate Adaptive Performance when it is not available on the hardware you work with. |
| [SimulatorProviderConstants](AdaptivePerformance.Simulator.Editor.SimulatorProviderConstants.md) | Static constants for the Simulator Provider. |
| [SimulatorProviderLoader](AdaptivePerformance.Simulator.Editor.SimulatorProviderLoader.md) | SimulatorProviderLoader implements the loader for the Adaptive Performance Device Simulator plugin. |
| [SimulatorProviderSettings](AdaptivePerformance.Simulator.Editor.SimulatorProviderSettings.md) | Provider Settings for Simulator Provider which controls the editor runtime asset instance which stores the Settings. |
| [SimulatorProviderSettingsEditor](AdaptivePerformance.Simulator.Editor.SimulatorProviderSettingsEditor.md) | This is custom Editor for Simulator Provider Settings. |
| [SketchUpImporter](SketchUpImporter.md) | Derives from AssetImporter to handle importing of SketchUp files. |
| [SketchupMaterialDescriptionPreprocessor](AssetImporters.SketchupMaterialDescriptionPreprocessor.md) | This is a default implementation for AssetPostProcessor.OnPreprocessMaterialDescription, this implementation converts material descriptions imported from Sketchup assets into materials for the internal rendering pipeline. |
| [SourceTextureInformation](AssetImporters.SourceTextureInformation.md) | Original texture data information. |
| [SpeedTree9Importer](SpeedTree.Importer.SpeedTree9Importer.md) | Represents the SpeedTree 9 asset importer, providing methods for processing and post-processing SpeedTree assets during import. |
| [SpeedTreeImporter](SpeedTreeImporter.md) | AssetImporter for importing SpeedTree model assets. |
| [SphereBoundsHandle](IMGUI.Controls.SphereBoundsHandle.md) | A compound handle to edit a sphere-shaped bounding volume in the Scene view. |
| [SpriteAtlasAsset](U2D.SpriteAtlasAsset.md) | SpriteAtlasAsset stores inputs for generating SpriteAtlas and generates atlas textures on Import. |
| [SpriteAtlasExtensions](U2D.SpriteAtlasExtensions.md) | Method extensions for SpriteAtlas in Editor. |
| [SpriteAtlasImporter](U2D.SpriteAtlasImporter.md) | SpriteAtlasImporter imports SpriteAtlasAsset and generates SpriteAtlas. |
| [SpriteAtlasUtility](U2D.SpriteAtlasUtility.md) | Utility methods to pack atlases in the Project. |
| [SpriteEditorExtension](U2D.SpriteEditorExtension.md) | Sprite extension methods that are accessible in Editor only. |
| [SpriteUtility](Sprites.SpriteUtility.md) | Helper utilities for accessing Sprite data. |
| [StackNode](Experimental.GraphView.StackNode.md) | Use this class to customize StackNodes and to manage dragging GraphElements over StackNodes. |
| [Stage](SceneManagement.Stage.md) | The Stage class represents an editing context which includes a collection of Scenes. |
| [StageUtility](SceneManagement.StageUtility.md) | Utility methods related to stages. |
| [StateMachineBehaviourContext](Animations.StateMachineBehaviourContext.md) | This class contains all the owner's information for this State Machine Behaviour. |
| [StaticOcclusionCulling](StaticOcclusionCulling.md) | StaticOcclusionCulling lets you perform static occlusion culling operations. |
| [StaticOcclusionCullingVisualization](StaticOcclusionCullingVisualization.md) | Used to visualize static occlusion culling at development time in Scene view. |
| [StickyNote](Experimental.GraphView.StickyNote.md) | Instantiates a [GraphElement] used for comment text. |
| [StickyNoteChangeEvent](Experimental.GraphView.StickyNoteChangeEvent.md) | The event sent when a [StickyNote] was changed. |
| [StrippingInfo](Build.Reporting.StrippingInfo.md) | The StrippingInfo object contains information about which native code modules in the engine are still present in the build, and the reasons why they are still present. |
| [SVGImporter](Unity.VectorGraphics.Editor.SVGImporter.md) | The SVG importer class. |
| [Sysroot](Sysroot.md) | Base class for implementing sysroots and toolchains for IL2CPP |
| [TagConstraintAttribute](ShaderKeywordFilter.TagConstraintAttribute.md) | Enable or disable shader keyword filter attributes based on shader tags. |
| [TagField](UIElements.TagField.md) | A TagField editor. For more information, refer to UXML element TagField. |
| [Task](VersionControl.Task.md) | A Task describes an instance of a version control operation. |
| [TerrainDetailMeshWizard](TerrainDetailMeshWizard.md) | Provides methods for displaying the detail mesh wizard. |
| [TerrainDetailTextureWizard](TerrainDetailTextureWizard.md) | Provides methods for displaying the detail texture wizard. |
| [TerrainInspectorUtility](TerrainTools.TerrainInspectorUtility.md) | Utility class for Terrain Inspector GUI. |
| [TerrainLayerInspector](TerrainLayerInspector.md) | The default Inspector class for Terrain Layer. |
| [TerrainLayerUtility](TerrainLayerUtility.md) | A set of helper functions for using terrain layers. |
| [TerrainPaintTool<T0>](TerrainTools.TerrainPaintTool_1.md) | Base class for terrain painting tools. |
| [TerrainPaintToolWithOverlays<T0>](TerrainTools.TerrainPaintToolWithOverlays_1.md) | Base class for Terrain painting tools, which inherit from Editor Tools. |
| [TerrainPaintToolWithOverlaysBase](TerrainTools.TerrainPaintToolWithOverlaysBase.md) | The abstract class that TerrainPaintToolWithOverlays inherits from. |
| [TerrainPaintUtilityEditor](TerrainTools.TerrainPaintUtilityEditor.md) | Terrain paint utility editor helper functions. |
| [TerrainToolShortcutContext](TerrainTools.TerrainToolShortcutContext.md) | The shortcut context that is active while editing Terrain. |
| [TerrainWizard](TerrainWizard.md) | Provides methods for displaying the terrain wizard. |
| [TextureGenerator](AssetImporters.TextureGenerator.md) | Experimental utilities for generating Texture2D. |
| [TextureImporter](TextureImporter.md) | Texture importer lets you modify Texture2D import settings from editor scripts. |
| [TextureImporterPlatformSettings](TextureImporterPlatformSettings.md) | Stores platform specifics settings of a TextureImporter. |
| [TextureImporterSettings](TextureImporterSettings.md) | Stores settings of a TextureImporter. |
| [ThreeDSMaterialDescriptionPreprocessor](AssetImporters.ThreeDSMaterialDescriptionPreprocessor.md) | This is a default implementation for AssetPostProcessor.OnPreprocessMaterialDescription, this implementation converts material descriptions imported from .3DS assets into materials for the internal rendering pipeline. |
| [TileBaseEditor](TileBaseEditor.md) | Default editor for TileBase assets. |
| [TileEditor](TileEditor.md) | Default editor for Tile assets. |
| [TokenNode](Experimental.GraphView.TokenNode.md) | The TokenNode class includes methods for creating and managing a Node that resembles a capsule. The TokenNode class includes a title, an icon, one input Port, and one output Port. |
| [ToolAttribute](EditorTools.ToolAttribute.md) | Base class from which EditorToolAttribute and EditorToolContextAttribute inherit. |
| [Toolbar](UIElements.Toolbar.md) | A toolbar for tool windows. For more information, refer to UXML element Toolbar. |
| [ToolbarBreadcrumbs](UIElements.ToolbarBreadcrumbs.md) | Creates a breadcrumb UI element for the toolbar to help users navigate a hierarchy. For example, the visual scripting breadcrumb toolbar makes it easier to explore scripts because users can jump to any level of the script by clicking a breadcrumb item. For more information, refer to UXML element ToolbarBreadcrumbs. |
| [ToolbarButton](UIElements.ToolbarButton.md) | Editor-only control that serves as a button in a Toolbar. |
| [ToolbarMenu](UIElements.ToolbarMenu.md) | A drop-down menu for the toolbar. For more information, refer to UXML element ToolbarMenu. |
| [ToolbarMenuElementExtensions](UIElements.ToolbarMenuElementExtensions.md) | An extension class that handles menu management for elements that are implemented with the IToolbarMenuElement interface, but are identical to DropdownMenu. |
| [ToolbarOverlay](Overlays.ToolbarOverlay.md) | ToolbarOverlay is an implementation of Overlay that provides a base for Overlays that can be placed in horizontal or vertical toolbars. |
| [ToolbarPopupSearchField](UIElements.ToolbarPopupSearchField.md) | The pop-up search field for the toolbar. The search field includes a menu button. For more information, refer to UXML element ToolbarPopupSearchField. |
| [ToolbarSearchField](UIElements.ToolbarSearchField.md) | A search field for the toolbar. For more information, refer to UXML element ToolbarSearchField. |
| [ToolbarSpacer](UIElements.ToolbarSpacer.md) | A toolbar spacer of static size. For more information, refer to UXML element ToolbarSpacer. |
| [ToolbarToggle](UIElements.ToolbarToggle.md) | A toggle for the toolbar. For more information, refer to UXML element ToolbarToggle. |
| [ToolManager](EditorTools.ToolManager.md) | This class manipulates editor tools in the Scene view. |
| [Tools](Tools.md) | Class used to manipulate the tools used in Unity's Scene View. |
| [TransformUtils](TransformUtils.md) | Editor Transform Utility Class. |
| [TreeView<T0>](IMGUI.Controls.TreeView_1.md) | The TreeView is an IMGUI control that lets you create tree views, list views and multi-column tables for Editor tools. |
| [TreeViewItem<T0>](IMGUI.Controls.TreeViewItem_1.md) | The TreeViewItem is used to build the tree representation of a tree data structure. |
| [TreeViewState<T0>](IMGUI.Controls.TreeViewState_1.md) | The TreeViewState contains serializable state information for the TreeView. |
| [TrueTypeFontImporter](TrueTypeFontImporter.md) | AssetImporter for importing Fonts. |
| [TypeCache](TypeCache.md) | Provides methods for fast type extraction from assemblies loaded into the Unity Domain. |
| [TypeDB](Build.Player.TypeDB.md) | Container for holding information about script type and property data. |
| [Undo](Undo.md) | Lets you register undo operations on specific objects you are about to perform changes on. |
| [UnityEventTools](Events.UnityEventTools.md) | Editor tools for working with persistent UnityEvents. |
| [UnityLinkerBuildPipelineData](UnityLinker.UnityLinkerBuildPipelineData.md) | Contains information for various IUnityLinkerProcessor callbacks. |
| [Unwrapping](Unwrapping.md) | Utility class for computing mesh UVs. |
| [UsageDial](AdaptivePerformance.UI.Editor.UsageDial.md) | Usage Dial is a VisualElement to display a values with a color dial. |
| [Utility](Playables.Utility.md) | Editor utility functions for the Playable graph and its nodes. |
| [UxmlAttributeConverter<T0>](UIElements.UxmlAttributeConverter_1.md) | Converts a UxmlAttribute type to and from a string. |
| [UxmlNamespacePrefixAttribute](UIElements.UxmlNamespacePrefixAttribute.md) | Attribute that can be used on an assembly to define an XML namespace prefix for a namespace. |
| [UxmlSerializedDataCreator](UIElements.UxmlSerializedDataCreator.md) | Editor utility methods for dealing with UxmlSerializedData. |
| [UxmlUpgradeService](UIElements.UxmlUpgradeService.md) | Service for applying UXML upgrades to VisualTreeAsset. |
| [VersionControlAttribute](VersionControl.VersionControlAttribute.md) | Allows you to mark a class as a version control system object. |
| [VersionControlDescriptor](VersionControl.VersionControlDescriptor.md) | Contains unique version control system name. |
| [VersionControlManager](VersionControl.VersionControlManager.md) | Manages version control systems. |
| [VersionControlObject](VersionControl.VersionControlObject.md) | The abstract base class for representing a version control system. |
| [VersionControlUtils](VersionControl.VersionControlUtils.md) | Contains version control system specific utility methods. |
| [VersionsInfo](PackageManager.VersionsInfo.md) | Contains information about available versions of a package, including compatible, latest, and recommended versions. |
| [VideoClipImporter](VideoClipImporter.md) | VideoClipImporter lets you modify VideoClip import settings from Editor scripts. |
| [VideoImporterTargetSettings](VideoImporterTargetSettings.md) | Importer settings that can have platform-specific values. |
| [Viewpoint<T0>](Viewpoint_1.md) | Defines a Viewpoint that can be selected from the Cameras overlay. |
| [WriteCommand](Build.Content.WriteCommand.md) | Container for holding information about a serialized file to be written. |

### Structs

| Struct | Description |
| --- | --- |
| [ActiveProfileChangedEventArgs](ShortcutManagement.ActiveProfileChangedEventArgs.md) | Provides data for the IShortcutManager.activeProfileChanged event. |
| [AdvancedObjectSelectorParameters](SearchService.AdvancedObjectSelectorParameters.md) | Struct containing the different parameters passed to the advanced object selector. |
| [AlbedoSwatchInfo](Rendering.AlbedoSwatchInfo.md) | Contains the custom albedo swatch data. |
| [AnimatorCondition](Animations.AnimatorCondition.md) | Condition that determines if a transition is taken. |
| [ArtifactID](Experimental.ArtifactID.md) | Uniquely identifies a produced artifact such as an imported asset (e.g. result of importing a texture). |
| [ArtifactKey](Experimental.ArtifactKey.md) | An ArtifactKey is used for specifying an artifact to lookup or produce. |
| [AssemblyDefinitionPlatform](Compilation.AssemblyDefinitionPlatform.md) | Contains information about a platform supported by the assembly definition files. |
| [AssetBundleBuild](AssetBundleBuild.md) | AssetBundle building map entry. |
| [AssetIndexChangeSet](Search.AssetIndexChangeSet.md) | Defines a set of changes that happens in order to update a search asset index. |
| [AtlasSettings](Sprites.AtlasSettings.md) | Describes the final atlas texture. |
| [AudioImporterSampleSettings](AudioImporterSampleSettings.md) | This structure contains a collection of settings used to define how an AudioClip should be imported. |
| [AudioTrackAttributes](Media.AudioTrackAttributes.md) | Descriptor for audio track format. |
| [BufferID](LightTransport.BufferID.md) | Unique identifier to a memory buffer in device. |
| [BufferSlice<T0>](LightTransport.BufferSlice_1.md) | Represents a typed view into a portion of a device buffer, enabling efficient memory management and type-safe buffer operations. |
| [BuildAssetBundlesParameters](BuildAssetBundlesParameters.md) | Provide various options to control the behavior of BuildPipeline.BuildAssetBundles. |
| [BuildFile](Build.Reporting.BuildFile.md) | Contains information about a single file produced by the build process. |
| [BuildPlayerOptions](BuildPlayerOptions.md) | Provide various options to control the behavior of BuildPipeline.BuildPlayer. |
| [BuildPlayerWithProfileOptions](BuildPlayerWithProfileOptions.md) | Provide various options to control the behavior of BuildPipeline.BuildPlayer when using a build profile. |
| [BuildSettings](Build.Content.BuildSettings.md) | Struct containing information on how to build content. |
| [BuildStep](Build.Reporting.BuildStep.md) | Contains information about a single step in the build process. |
| [BuildStepMessage](Build.Reporting.BuildStepMessage.md) | Contains information about a single log message recorded during the build process. |
| [BuildSummary](Build.Reporting.BuildSummary.md) | Contains overall summary information about a build. |
| [BuildUsageTagGlobal](Build.Content.BuildUsageTagGlobal.md) | Container for holding information about lighting information being used in a build. |
| [CacheServerConnectionChangedParameters](CacheServerConnectionChangedParameters.md) | Struct used for AssetDatabase.cacheServerConnectionChanged. |
| [CameraProjectionCache](CameraProjectionCache.md) | Project points from world to screen space. |
| [ChangeAssetObjectPropertiesEventArgs](ChangeAssetObjectPropertiesEventArgs.md) | A change of this type indicates that a property of an asset object in memory has changed. This happens for example when Undo.RecordObject is used with an instance of an asset (e.g. Texture). Note that this only covers changes to asset objects in memory and not changes to assets in the project on disk. |
| [ChangeChildrenOrderEventArgs](ChangeChildrenOrderEventArgs.md) | A change of this type indicates that a GameObject's children have been reordered. This happens when Undo.RegisterChildrenOrderUndo is called or when reordering a child in the hierarchy under the same parent. |
| [ChangeGameObjectOrComponentPropertiesEventArgs](ChangeGameObjectOrComponentPropertiesEventArgs.md) | A change of this type indicates that a property of a GameObject or Component has changed. This happens for example when Undo.RecordObject is used with an instance of a Component. |
| [ChangeGameObjectParentEventArgs](ChangeGameObjectParentEventArgs.md) | A change of this type indicates that the parent of a GameObject has changed. This happens when Undo.SetTransformParent or SceneManager.MoveGameObjectToScene is used. |
| [ChangeGameObjectStructureEventArgs](ChangeGameObjectStructureEventArgs.md) | A change of this type indicates that the structure of a GameObject has changed. This happens when a component is added to or removed from the GameObject using Undo.AddComponent or Undo.DestroyObjectImmediate. |
| [ChangeGameObjectStructureHierarchyEventArgs](ChangeGameObjectStructureHierarchyEventArgs.md) | A change of this type indicates that the structure of a GameObject has changed and any GameObject in the hierarchy below it might have changed. This happens for example when Undo.RegisterFullObjectHierarchyUndo is used. |
| [ChangeRootOrderEventArgs](ChangeRootOrderEventArgs.md) | A change of this type indicates that a GameObject placed at the scene root has been reordered. This happens when Undo.SetSiblingIndex is called or when reordering a root GameObject in the hierarchy under the same parent. |
| [ChangeSceneEventArgs](ChangeSceneEventArgs.md) | A change of this type indicates that an open scene has been changed ("dirtied") without any more specific information available. This happens for example when EditorSceneManager.MarkSceneDirty is used. |
| [ChannelClientInfo](MPE.ChannelClientInfo.md) | A structure that contains all of a ChannelClient's connection data. |
| [ChannelClientScope](MPE.ChannelClientScope.md) | Scope that can be use to open a channel client on a specific channel and close the channel when the scope ends. |
| [ChannelInfo](MPE.ChannelInfo.md) | A structure that contains the connection information of a Channel in ChannelService. |
| [ChannelScope](MPE.ChannelScope.md) | Scope that cna be use to open a channel and that will close the channel when the scope ends. |
| [ChildAnimatorState](Animations.ChildAnimatorState.md) | Structure that represents a state in the context of its parent state machine. |
| [ChildAnimatorStateMachine](Animations.ChildAnimatorStateMachine.md) | Structure that represents a state machine in the context of its parent state machine. |
| [ChildMotion](Animations.ChildMotion.md) | Structure that represents a motion in the context of its parent blend tree. |
| [ClipAnimationInfoCurve](ClipAnimationInfoCurve.md) | Stores a curve and its name that will be used to create additional curves during the import process. |
| [CompilerMessage](Compilation.CompilerMessage.md) | Compiler Message. |
| [ContentBuildProfileEvent](Build.Content.ContentBuildProfileEvent.md) | Details about a profile event captured using the ContentBuildInterface.BeginProfileCapture and ContentBuildInterface.EndProfileCapture APIs. |
| [CreateAssetObjectEventArgs](CreateAssetObjectEventArgs.md) | A change of this type indicates that an asset object has been created. This happens for example when Undo.RegisterCreatedObjectUndo is used with an instance of an asset (e.g. Texture). Note that this only covers creation of asset objects in memory and not creation of new assets in the project on disk. |
| [CreateGameObjectHierarchyEventArgs](CreateGameObjectHierarchyEventArgs.md) | A change of this type indicates that a GameObject has been created, possibly with additional objects below it in the hierarchy. This happens for example when Undo.RegisterCreatedObjectUndo is used with a GameObject. |
| [CurveFilterOptions](Animations.CurveFilterOptions.md) | The keyframe reduction settings for compressing animation curves. |
| [CustomObjectIndexerTarget](Search.CustomObjectIndexerTarget.md) | Represents a descriptor for the object that is about to be indexed. It stores a reference to the object itself as well as an already set up SerializedObject. |
| [DataModeChangeEventArgs](DataModeChangeEventArgs.md) | Container for the different parameters of the IDataModeController.dataModeChanged event. |
| [DefaultPreset](Presets.DefaultPreset.md) | This structure defines a default Preset. See Preset.GetDefaultListForType and Preset.SetDefaultListForType for usage. |
| [DependencyInfo](PackageManager.DependencyInfo.md) | Structure that contains information about a package's dependencies, including the package name and version requirements. |
| [DestroyAssetObjectEventArgs](DestroyAssetObjectEventArgs.md) | A change of this type indicates that an asset object has been destroyed. This happens for example when Undo.DestroyObjectImmediate is used with an instance of an asset (e.g. Texture). Note that this only covers destruction of asset objects in memory and not deletion of assets in the project on disk. |
| [DestroyGameObjectHierarchyEventArgs](DestroyGameObjectHierarchyEventArgs.md) | A change of this type indicates that a GameObject and the entire hierarchy below it has been destroyed. This happens for example when Undo.DestroyObjectImmediate is used with an GameObject. |
| [DetailBrushBounds](TerrainTools.DetailBrushBounds.md) | Represents a container for brush bound data. |
| [DragAndDropWindowTarget](DragAndDropWindowTarget.md) | IDs for core windows. These are used by the DragAndDrop.RemoveHandler API. |
| [EditorCurveBinding](EditorCurveBinding.md) | Identifies an animatable property on a Component or GameObject. |
| [EventID](LightTransport.EventID.md) | Unique identifier for tracking asynchronous operations executing on a device context. |
| [ExternalFileReference](Build.Content.ExternalFileReference.md) | Desribes an externally referenced file. This is returned as part of the WriteResult when writing a serialized file. |
| [GameManagerDependencyInfo](Build.Content.GameManagerDependencyInfo.md) | Contains dependency information for internal Unity game manager classes. Call ContentBuildInterface.WriteGameManagersSerializedFile or ContentBuildInterface.CalculatePlayerDependenciesForGameManagers to get an instance of this class. |
| [GlobalObjectId](GlobalObjectId.md) | Unique and stable project-scoped identifier for objects in scenes and in other types of assets for use at authoring time. |
| [GpuBvhBuildOptions](Embree.GpuBvhBuildOptions.md) | Options for bounding volume hierarchy (BVH) build. |
| [GpuBvhPrimitiveDescriptor](Embree.GpuBvhPrimitiveDescriptor.md) | Characteristics of a primitive used in the BVH build. |
| [GraphViewChange](Experimental.GraphView.GraphViewChange.md) | Set of changes in the graph that can be intercepted. |
| [H264EncoderAttributes](Media.H264EncoderAttributes.md) | Descriptor for H.264 encoder attributes. |
| [InSceneAssetInformation](InSceneAssetInformation.md) | Provides information related to an in-scene asset collected during a InSceneAssetUtility.CollectInSceneAssets call. |
| [KeyCombination](ShortcutManagement.KeyCombination.md) | Represents a combination of a non-modifier key and zero or more modifier keys. |
| [MainToolbarContent](Toolbars.MainToolbarContent.md) | A descriptor for the visual content of a main toolbar element. |
| [ManagedReferenceMissingType](ManagedReferenceMissingType.md) | Represents a managed reference object that has a missing type. |
| [MediaRational](Media.MediaRational.md) | Rational number useful for expressing fractions precisely. |
| [MediaTime](Media.MediaTime.md) | Time representation for use with media containers. |
| [NamedBuildTarget](Build.NamedBuildTarget.md) | Identifies which platform's build settings an API applies to. |
| [NodeCreationContext](Experimental.GraphView.NodeCreationContext.md) | This struct represents the context when the user initiates creating a graph node. |
| [ObjectChangeEventStream](ObjectChangeEventStream.md) | Represents a stream of events that describes the changes applied to objects in memory over the course of a frame. |
| [ObjectIdentifier](Build.Content.ObjectIdentifier.md) | Struct that identifies a specific object project wide. |
| [ObjectReferenceKeyframe](ObjectReferenceKeyframe.md) | Keyframe to an Object reference. |
| [ObjectSerializedInfo](Build.Content.ObjectSerializedInfo.md) | Struct containing details about how an object was serialized. |
| [PackedAssetInfo](Build.Reporting.PackedAssetInfo.md) | Contains information about a range of bytes in a file in the build output. |
| [ParseResult<T0>](Search.ParseResult_1.md) | A ParseResult represents the result of a parsing operation. |
| [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md) | Represents a list of Unity Object and DOTS Entity IDs that picking algorithms can either consider or discard. |
| [PresetType](Presets.PresetType.md) | Stores a type to which a Preset can be applied. |
| [ProbeBakeRequest](LightTransport.ProbeBakeRequest.md) | The ProbeBakeRequest contains all the data needed to bake a collection of probes. Can be added to a BakeInput. |
| [ProfilerCategoryInfo](Profiling.ProfilerCategoryInfo.md) | Category information descriptor structure. |
| [ProfilerCounterDescriptor](Unity.Profiling.Editor.ProfilerCounterDescriptor.md) | Provides a descriptor for a Profiler counter. |
| [PropertyDatabaseRecordKey](Search.PropertyDatabaseRecordKey.md) | The key of a record that is stored in the PropertyDatabase. |
| [QueryFilterOperator](Search.QueryFilterOperator.md) | A QueryFilterOperator defines a boolean operator between a value returned by a filter and an operand inputted in the search query. |
| [QueryGraphOptimizationOptions](Search.QueryGraphOptimizationOptions.md) | Structure containing the different options used to optimize a query graph. |
| [QueryToken](Search.QueryToken.md) | Represents a token of a query string. |
| [QueryValidationOptions](Search.QueryValidationOptions.md) | Struct containing the available query validation options. |
| [RenderPickingArgs](RenderPickingArgs.md) | Provides information about what is expected to render during the current picking rendering callback. |
| [RenderPickingResult](RenderPickingResult.md) | This struct contains information to notify Unity the outcome of this render picking callback. |
| [ResourceFile](Build.Content.ResourceFile.md) | Details about a specific file written by the ContentBuildInterface.WriteSerializedFile or ContentBuildInterface.WriteSceneSerializedFile APIs. |
| [Sample](PackageManager.UI.Sample.md) | Struct for a package's sample, which is accessible from the Details panel of the Package Manager window. |
| [SceneDependencyInfo](Build.Content.SceneDependencyInfo.md) | Scene dependency information generated from the ContentBuildInterface.CalculatePlayerDependenciesForScene API. |
| [SceneStateHash](Experimental.Rendering.SceneStateHash.md) | This class contains hashes that represents the Scene state. |
| [ScenesUsingAsset](Build.Reporting.ScenesUsingAsset.md) | Contains information about which scenes in a build have references to an Asset in the build. |
| [ScriptCompilationResult](Build.Player.ScriptCompilationResult.md) | Struct with result information returned from the PlayerBuildInterface.CompilePlayerScripts API. |
| [ScriptCompilationSettings](Build.Player.ScriptCompilationSettings.md) | Struct containing information on how to build scripts. |
| [SearchColumnCompareArgs](Search.SearchColumnCompareArgs.md) | Search column compare arguments are used by SearchColumn.comparer to sort search results. |
| [SearchColumnEventArgs](Search.SearchColumnEventArgs.md) | Search column event arguments are used by SearchColumn.getter, SearchColumn.drawer and SearchColumn.setter delegates. |
| [SearchDocument](Search.SearchDocument.md) | Represents a searchable document that has been indexed. |
| [SearchExpressionContext](Search.SearchExpressionContext.md) | This context encapsulate all the datas needed to evaluate a SearchExpression and it allows user to interact with the evaluation runtime of an expression. A SearchExpressionContext is created automatically with a SearchExpressionRuntime anytime SearchExpression.Execute is called. |
| [SearchExpressionRuntime](Search.SearchExpressionRuntime.md) | Encapsulate all the runtime data needed to evaluate a root expression and all its parameters. This class contains the SearchContext that created the root SearchExpression and all the stack frames needed to evaluate all the nested SearchExpression. |
| [SearchField](Search.SearchField.md) | Search item field used by the property table and selector systems. |
| [SearchMonitorView](Search.SearchMonitorView.md) | Scoped search monitor view. |
| [SearchProposition](Search.SearchProposition.md) | Search propositions are used to display choices to the user to add new filters to a search query. |
| [SearchResult](Search.SearchResult.md) | Contains a SearchItem that was retrieved from a query. |
| [SearchSelectorArgs](Search.SearchSelectorArgs.md) | Search selector arguments used when the search selector callback is invoked. |
| [SearchValue](Search.SearchValue.md) | SearchValue is used to extend a QueryEngine with custom type parsers and filter operators to search results by value. |
| [SearchWindowContext](Experimental.GraphView.SearchWindowContext.md) | This structure includes parameters for configuring the search window. |
| [SerializedLocation](Build.Content.SerializedLocation.md) | Struct containing information about where an object was serialized. |
| [ShaderBuildSettings](Shaders.ShaderBuildSettings.md) | Settings configuration data for how the shaders are handled during the build process. |
| [ShaderCompilerData](Rendering.ShaderCompilerData.md) | Collection of data used for shader variants generation, including targeted platform data and the keyword set representing a specific shader variant. |
| [ShaderInfo](ShaderInfo.md) | Contains the following information about a shader: -If the shader has compilation errors or warnings. -If the shader is supported on the currently selected platform. -The name of the shader. |
| [ShaderMessage](ShaderMessage.md) | Contains information about messages generated by Unity's Shader Compiler. |
| [ShaderSnippetData](Rendering.ShaderSnippetData.md) | Collection of properties about the specific shader code being compiled. |
| [ShortcutArguments](ShortcutManagement.ShortcutArguments.md) | Provides data for shortcut action methods invoked by the shortcut system. |
| [ShortcutBinding](ShortcutManagement.ShortcutBinding.md) | Represents a key binding used to trigger a shortcut. |
| [ShortcutBindingChangedEventArgs](ShortcutManagement.ShortcutBindingChangedEventArgs.md) | Provides data for the IShortcutManager.shortcutBindingChanged event. |
| [SketchUpImportCamera](SketchUpImportCamera.md) | Structure to hold camera data extracted from a SketchUp file. |
| [SketchUpImportScene](SketchUpImportScene.md) | Structure to hold scene data extracted from a SketchUp file. |
| [SpriteAtlasPackingSettings](U2D.SpriteAtlasPackingSettings.md) | Settings to use during the packing process for this SpriteAtlas. |
| [SpriteAtlasTextureSettings](U2D.SpriteAtlasTextureSettings.md) | Texture settings for the packed texture generated by SpriteAtlas. |
| [SpriteImportData](AssetImporters.SpriteImportData.md) | Struct that represents how Sprite asset should be generated when calling TextureGenerator.GenerateTexture. |
| [SpriteMetaData](SpriteMetaData.md) | Editor data used in producing a Sprite. |
| [StageHandle](SceneManagement.StageHandle.md) | Struct that represents a stage handle. |
| [StringView](Search.StringView.md) | Structure that holds a view on a string, with a specified range of [startIndex, endIndex[. |
| [TakeInfo](TakeInfo.md) | A Takeinfo object contains all the information needed to describe a take. |
| [TextureGenerationOutput](AssetImporters.TextureGenerationOutput.md) | Structure that represents the result from calling TextureGenerator.GenerateTexture. |
| [TextureGenerationSettings](AssetImporters.TextureGenerationSettings.md) | Represents how a texture should be generated from calling TextureGenerator.GenerateTexture. |
| [TexturePropertyDescription](AssetImporters.TexturePropertyDescription.md) | Contains a set of typed properties for describing a texture input of a MaterialDescription. |
| [TierSettings](Rendering.TierSettings.md) | A struct that represents graphics settings for a given build target and graphics tier. |
| [TouchEvent](DeviceSimulation.TouchEvent.md) | Representation of a single touch event coming from a Device Simulator. Subscribe to DeviceSimulator.touchScreenInput to receive these events. |
| [UndoPropertyModification](UndoPropertyModification.md) | Additional resources: Undo.postprocessModifications. |
| [UndoRedoInfo](UndoRedoInfo.md) | Additional resources: Undo.undoRedoEvent. |
| [UnwrapParam](UnwrapParam.md) | Unwrapping settings. |
| [UpdatePrefabInstancesEventArgs](UpdatePrefabInstancesEventArgs.md) | A change of this type indicates that prefab instances in an open scene have been updated due to a change to the source prefab. |
| [VideoTrackAttributes](Media.VideoTrackAttributes.md) | Descriptor for audio track format. |
| [VideoTrackEncoderAttributes](Media.VideoTrackEncoderAttributes.md) | Descriptor for video track format. |
| [VP8EncoderAttributes](Media.VP8EncoderAttributes.md) | Descriptor for VP8 encoder attributes. |
| [WriteManagerParameters](Build.Content.WriteManagerParameters.md) | Defines the write parameters for the ContentBuildInterface.WriteGameManagersSerializedFile function. |
| [WriteParameters](Build.Content.WriteParameters.md) | This struct collects all the WriteSerializedFile parameters in to a single place. |
| [WriteResult](Build.Content.WriteResult.md) | Struct containing the results from the ContentBuildPipeline.WriteSerialziedFile and ContentBuildPipeline.WriteSceneSerialziedFile APIs. |
| [WriteSceneParameters](Build.Content.WriteSceneParameters.md) | This struct collects all the WriteSceneSerializedFile parameters in to a single place. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [AdvancedObjectSelectorEventType](SearchService.AdvancedObjectSelectorEventType.md) | Enum that defines the type of events that are possible when calling a custom advanced object selector. |
| [AndroidApplicationEntry](AndroidApplicationEntry.md) | Options for which application entries to include when Unity generates a Gradle project. |
| [AndroidArchitecture](AndroidArchitecture.md) | Android CPU architecture. |
| [AndroidAutoRotationBehavior](AndroidAutoRotationBehavior.md) | Options to control the application window orientation when Default orientation is set to Auto rotation. |
| [AndroidBlitType](AndroidBlitType.md) | Describes the method for how content is displayed on the screen. |
| [AndroidBuildSystem](AndroidBuildSystem.md) | Type of Android build system. |
| [AndroidBuildType](AndroidBuildType.md) | Build configurations for the generated project. |
| [AndroidDisplayOptions](AndroidDisplayOptions.md) | Options to configure how your application renders on Android devices. |
| [AndroidETC2FallbackOverride](AndroidETC2FallbackOverride.md) | This enumeration has values for different qualities to decompress an ETC2 texture on Android devices that don't support the ETC2 texture format. |
| [AndroidGamepadSupportLevel](AndroidGamepadSupportLevel.md) | Gamepad support level for Android TV. |
| [AndroidPreferredDataLocation](AndroidPreferredDataLocation.md) | Preferred data location. |
| [AndroidPreferredInstallLocation](AndroidPreferredInstallLocation.md) | Options for preferred storage location for the application installation on Android devices. |
| [AndroidSdkVersions](AndroidSdkVersions.md) | The Android API levels to specify in scripts. |
| [AndroidShowActivityIndicatorOnLoading](AndroidShowActivityIndicatorOnLoading.md) | Application should show ActivityIndicator when loading. |
| [AndroidSplashScreenScale](AndroidSplashScreenScale.md) | Android splash screen scale modes. |
| [AnimatorConditionMode](Animations.AnimatorConditionMode.md) | Options for specifying the equality or comparison operator to evaluate a condition with. |
| [AnimatorLayerBlendingMode](Animations.AnimatorLayerBlendingMode.md) | Specifies how the layer is blended with the previous layers. |
| [ApiCompatibilityLevel](ApiCompatibilityLevel.md) | .NET API compatibility level. |
| [AppleMobileArchitecture](AppleMobileArchitecture.md) | Apple Mobile CPU architecture. |
| [AppleMobileArchitectureSimulator](AppleMobileArchitectureSimulator.md) | Apple mobile CPU architecture options for the Simulator. |
| [AscentCalculationMode](AscentCalculationMode.md) | Method used for calculating a font's ascent. |
| [AssembliesType](Compilation.AssembliesType.md) | Flags for Assembly. |
| [AssemblyBuilderFlags](Compilation.AssemblyBuilderFlags.md) | Flags used by AssemblyBuilder to control assembly build. |
| [AssemblyBuilderStatus](Compilation.AssemblyBuilderStatus.md) | Status of the AssemblyBuilder build. |
| [AssemblyDefinitionReferenceType](Compilation.AssemblyDefinitionReferenceType.md) | Assembly definition file reference type. |
| [AssemblyFlags](Compilation.AssemblyFlags.md) | Flags for Assembly. |
| [AssetDeleteResult](AssetDeleteResult.md) | Result of Asset delete operation |
| [AssetMoveResult](AssetMoveResult.md) | Result of Asset move |
| [AssetPathToGUIDOptions](AssetPathToGUIDOptions.md) | Asset path to GUID options. |
| [AssetPipelineMode](AssetPipelineMode.md) | Selects the Assetpipeline mode to use. |
| [AudioSampleRateSetting](AudioSampleRateSetting.md) | The sample rate setting used within the AudioImporter. This defines the sample rate conversion of audio on import. |
| [BatchRendererGroupStrippingMode](Rendering.BatchRendererGroupStrippingMode.md) | Enum of the different modes of operation for BatchRendererGroup shader variant stripping. |
| [BlendTreeType](Animations.BlendTreeType.md) | The type of blending algorithm that the blend tree uses. |
| [BrushGUIEditFlags](TerrainTools.BrushGUIEditFlags.md) | Flags that specify which brush controls the [IOnInspectorGUI.ShowBrushesGUI] method displays. |
| [BuildAssetBundleOptions](BuildAssetBundleOptions.md) | Asset Bundle building options. |
| [BuildOptions](BuildOptions.md) | Options to configure a build. You can combine multiple build options together. |
| [BuildResult](Build.Reporting.BuildResult.md) | Describes the outcome of the build process. |
| [BuildTarget](BuildTarget.md) | Specifies the target platform for a Player or AssetBundle build. |
| [BuildTargetGroup](BuildTargetGroup.md) | Build target group. |
| [BuildType](Build.Reporting.BuildType.md) | Build type. |
| [CacheServerMode](CacheServerMode.md) | Selects the cache server configuration mode. |
| [CacheServerValidationMode](CacheServerValidationMode.md) | Options for the accelerate server validation mode. |
| [CanAppendBuild](CanAppendBuild.md) | Whether you can append an existing build using BuildOptions.AcceptExternalModificationsToPlayer. |
| [Capabilities](Experimental.GraphView.Capabilities.md) | Capabilities used by Manipulators to easily determine valid actions on a GraphElement. |
| [CheckoutMode](VersionControl.CheckoutMode.md) | What to checkout when starting the Checkout task through the version control Provider. |
| [ClipAnimationMaskType](ClipAnimationMaskType.md) | AnimationClip mask options for ModelImporterClipAnimation. |
| [CodeOptimization](Compilation.CodeOptimization.md) | Code optimization mode defines whether UnityEditor compiles scripts in Debug or Release mode. |
| [CompilerMessageType](Compilation.CompilerMessageType.md) | Compiler message type. |
| [CompletionAction](VersionControl.CompletionAction.md) | Different actions a version control task can do upon completion. |
| [ContentBuildFlags](Build.Content.ContentBuildFlags.md) | Build options for content. |
| [CoppaCompliance](CoppaCompliance.md) | The enumerated states of the project's Coppa compliance setting. |
| [D3D11FullscreenMode](D3D11FullscreenMode.md) | Direct3D 11 fullscreen mode. |
| [DataMode](DataMode.md) | Options for the different DataModes of an EditorWindow. |
| [DependencyType](Build.Content.DependencyType.md) | Dependency calculation flags to control what is returned, and how it operates. |
| [DialogIconType](DialogIconType.md) | Specifies the icon to display in a dialog created with EditorDialog. |
| [DialogOptOutDecisionType](DialogOptOutDecisionType.md) | Gives the user the option to stop the dialog box appearing again. This decision applies to the current user only. |
| [DialogResult](DialogResult.md) | The button chosen by a user when shown a dialog with EditorDialog.DisplayComplexDecisionDialog or EditorDialog.DisplayComplexDecisionDialogWithOptOut. |
| [Direction](Experimental.GraphView.Direction.md) | Port direction (in or out). |
| [DisplayMode](Search.DisplayMode.md) | Options for setting the display mode to use for a search view. |
| [DockPosition](Overlays.DockPosition.md) | DockPosition describes the alignment of an Overlay within a DockZone. |
| [DockZone](Overlays.DockZone.md) | DockZone describes the area of the screen that an Overlay is displayed in. |
| [DragAndDropVisualMode](DragAndDropVisualMode.md) | Visual indication mode for Drag & Drop operation. |
| [DrawCameraMode](DrawCameraMode.md) | Drawing modes for Handles.DrawCamera. |
| [EditorActionResult](Actions.EditorActionResult.md) | The state that the EditorAction was completed in. |
| [EditorAssembliesCompatibilityLevel](EditorAssembliesCompatibilityLevel.md) | .NET API compatibility level. |
| [EditorSelectedRenderState](EditorSelectedRenderState.md) | The editor selected render mode for Scene View selection. |
| [EditorSkin](EditorSkin.md) | Enum that selects which skin to return from EditorGUIUtility.GetBuiltinSkin. |
| [EnterPlayModeOptions](EnterPlayModeOptions.md) | Determines the flags for the Enter Play Mode Options in the Unity Editor. |
| [ErrorCode](PackageManager.ErrorCode.md) | An enumeration that defines the specific types of errors that can occur during Package Manager operations. |
| [EventDataSerialization](MPE.EventDataSerialization.md) | The Serialization type for sending a message, with arguments, using the EventService. For more information about argument serialization, see ChannelService.Broadcast and ChannelService.Emit. |
| [EventPropagation](Experimental.GraphView.EventPropagation.md) | Value that determines if a event handler stops propagation of events or allows it to continue. |
| [ExportPackageOptions](ExportPackageOptions.md) | Export package option. Multiple options can be combined together using the | operator. |
| [FetchPreviewOptions](Search.FetchPreviewOptions.md) | Options for the search provider on how the preview should be fetched. |
| [FileMode](VersionControl.FileMode.md) | Mode of the file. |
| [FileType](Build.Content.FileType.md) | Enum description of the type of file an object comes from. |
| [FilterAction](ShaderKeywordFilter.FilterAction.md) | Whether shader keyword filter attributes include the keywords, remove the keywords or do nothing, based on the attribute condition evaluation. |
| [FoliageIndex](TerrainTools.FoliageIndex.md) | The index at which you should place the foliage tools in the Terrain Tools overlay. |
| [FontRenderingMode](FontRenderingMode.md) | Font rendering mode constants for TrueTypeFontImporter. |
| [FontTextureCase](FontTextureCase.md) | Texture case constants for TrueTypeFontImporter. |
| [ForceReserializeAssetsOptions](ForceReserializeAssetsOptions.md) | Options for AssetDatabase.ForceReserializeAssets. |
| [GfxThreadingMode](GfxThreadingMode.md) | Enum used to specify the threading mode to use. |
| [GizmoType](GizmoType.md) | Determines how a gizmo is drawn or picked in the Unity editor. |
| [GpuBvhBuildQuality](Embree.GpuBvhBuildQuality.md) | BVH build quality. |
| [GraphicsJobMode](GraphicsJobMode.md) | Enum used to specify the graphics jobs mode to use. |
| [HierarchyDropFlags](HierarchyDropFlags.md) | Define how dragged objects should be dropped relative to already existing Hierarchy items. |
| [HighlightSearchMode](HighlightSearchMode.md) | Used to specify how to find a given element in the editor to highlight. |
| [IconKind](IconKind.md) | Icon kind. |
| [IconOverlayType](VersionControl.IconOverlayType.md) | Type of icon overlay. |
| [Il2CppCodeGeneration](Build.Il2CppCodeGeneration.md) | Options to control code generation for IL2CPP compiler. |
| [Il2CppCompilerConfiguration](Il2CppCompilerConfiguration.md) | C++ compiler configuration used when compiling IL2CPP generated code. |
| [Il2CppStacktraceInformation](Il2CppStacktraceInformation.md) | Stack trace information options to choose how much information to include in IL2CPP generated stack traces. |
| [ImportAssetOptions](ImportAssetOptions.md) | Asset importing options. |
| [ImportLogFlags](AssetImporters.ImportLogFlags.md) | A value indicating the severity of an import log. |
| [IndexingOptions](Search.IndexingOptions.md) | Use Indexing options to specify the contents of your search index. |
| [InsecureHttpOption](InsecureHttpOption.md) | Options for allowing plain text HTTP connections for UnityWebRequest. |
| [InteractionMode](InteractionMode.md) | The mode of interaction, user or automated, that an API method is called with. |
| [iOSAppInBackgroundBehavior](iOSAppInBackgroundBehavior.md) | Application behavior when entering background. |
| [iOSBackgroundMode](iOSBackgroundMode.md) | Background modes supported by the application corresponding to project settings in Xcode. |
| [iOSLaunchScreenImageType](iOSLaunchScreenImageType.md) | iOS launch screen settings. |
| [iOSLaunchScreenType](iOSLaunchScreenType.md) | iOS launch screen settings. |
| [iOSSdkVersion](iOSSdkVersion.md) | Supported iOS SDK versions. |
| [iOSShowActivityIndicatorOnLoading](iOSShowActivityIndicatorOnLoading.md) | Activity Indicator on loading. |
| [iOSStatusBarStyle](iOSStatusBarStyle.md) | iOS status bar style. |
| [iOSTargetDevice](iOSTargetDevice.md) | Target iOS device. |
| [LaunchResult](Build.LaunchResult.md) | Describes the outcome of the application launch process. |
| [Layout](Overlays.Layout.md) | Possible layouts for an overlay. |
| [LineEndingsMode](LineEndingsMode.md) | Defines the type of line endings used when creating new C# files from within the editor. |
| [LogLevel](PackageManager.LogLevel.md) | Options for different levels of log information supported by the Package Manager. |
| [MacFullscreenMode](MacFullscreenMode.md) | Mac fullscreen mode. |
| [MainToolbarDockPosition](Toolbars.MainToolbarDockPosition.md) | Use this enum to specify the default dock position of the element: the left, the middle, or the right. |
| [ManagedStrippingLevel](ManagedStrippingLevel.md) | Defines how aggressively Unity strips unused managed (C#) code. |
| [MaterialIndex](TerrainTools.MaterialIndex.md) | The index at which you should place the material tools in the Terrain Tools overlay. |
| [MeshDeformation](MeshDeformation.md) | Specifies which method Unity uses to process mesh deformations for skinning. |
| [MeshOptimizationFlags](MeshOptimizationFlags.md) | Options to control the optimization of mesh data during asset import. |
| [MessageType](MessageType.md) | User message types. |
| [MobileTextureSubtarget](MobileTextureSubtarget.md) | Compressed texture format for target build platform. |
| [ModelImporterAnimationCompression](ModelImporterAnimationCompression.md) | Animation compression options for ModelImporter. |
| [ModelImporterAnimationType](ModelImporterAnimationType.md) | Animation mode for ModelImporter. |
| [ModelImporterAvatarSetup](ModelImporterAvatarSetup.md) | Set the Avatar generation mode for ModelImporter. |
| [ModelImporterGenerateAnimations](ModelImporterGenerateAnimations.md) | Animation generation options for ModelImporter. These options relate to the legacy Animation system, they should only be used when ModelImporter.animationType==ModelImporterAnimationType.Legacy. |
| [ModelImporterHumanoidOversampling](ModelImporterHumanoidOversampling.md) | Humanoid Oversampling available multipliers. |
| [ModelImporterIndexFormat](ModelImporterIndexFormat.md) | Format of the imported mesh index buffer data. |
| [ModelImporterMaterialImportMode](ModelImporterMaterialImportMode.md) | Material import options for ModelImporter. |
| [ModelImporterMaterialLocation](ModelImporterMaterialLocation.md) | Material import options for ModelImporter. |
| [ModelImporterMaterialName](ModelImporterMaterialName.md) | Material naming options for ModelImporter. |
| [ModelImporterMaterialSearch](ModelImporterMaterialSearch.md) | Material search options for ModelImporter. |
| [ModelImporterMeshCompression](ModelImporterMeshCompression.md) | Mesh compression options for ModelImporter. |
| [ModelImporterNormalCalculationMode](ModelImporterNormalCalculationMode.md) | Normal generation options for ModelImporter. |
| [ModelImporterNormals](ModelImporterNormals.md) | Normal generation options for ModelImporter. |
| [ModelImporterNormalSmoothingSource](ModelImporterNormalSmoothingSource.md) | Source of smoothing information for calculation of normals in ModelImporter. |
| [ModelImporterSecondaryUVMarginMethod](ModelImporterSecondaryUVMarginMethod.md) | Methods for handling margins during lightmap UV generation in ModelImporter. |
| [ModelImporterSkinWeights](ModelImporterSkinWeights.md) | Skin weights options for ModelImporter. |
| [ModelImporterTangents](ModelImporterTangents.md) | Vertex tangent generation options for ModelImporter. |
| [ModelImporterTangentSpaceMode](ModelImporterTangentSpaceMode.md) | Tangent space generation options for ModelImporter. |
| [MouseCursor](MouseCursor.md) | Custom mouse cursor shapes used with EditorGUIUtility.AddCursorRect. |
| [NeighborTerrainsIndex](TerrainTools.NeighborTerrainsIndex.md) | The index at which you should place the neighbor terrain tools in the Terrain Tools overlay. |
| [NewSceneMode](SceneManagement.NewSceneMode.md) | Used when creating a new Scene in the Editor. |
| [NewSceneSetup](SceneManagement.NewSceneSetup.md) | Used when creating a new Scene in the Editor. |
| [NormalMapEncoding](NormalMapEncoding.md) | Describes the encoding of normal maps. |
| [ObjectChangeKind](ObjectChangeKind.md) | This enumeration describes the different kind of changes that can be tracked in an ObjectChangeEventStream. Each event has a corresponding type in ObjectChangeEvents. |
| [ObjectMatchMode](ObjectMatchMode.md) | Enum for controlling how e.g. GameObjects and Components are matched. |
| [ObjectSelectorSearchEndSessionModes](SearchService.ObjectSelectorSearchEndSessionModes.md) | A bit field that contains the different modes to end an Object Selector Search session. |
| [OnlineState](VersionControl.OnlineState.md) | Represent the connection state of the version control provider. |
| [OnOpenAssetAttributeMode](Callbacks.OnOpenAssetAttributeMode.md) | Indicates whether OnOpenAssetAttribute decorated method is a validation function that checks if asset opening is handled by Unity or a custom script. |
| [OpenSceneMode](SceneManagement.OpenSceneMode.md) | Used when opening a Scene in the Editor to specify how a Scene should be opened. |
| [Orientation](Experimental.GraphView.Orientation.md) | Graph element orientation. |
| [OSArchitecture](Build.OSArchitecture.md) | Enum representing processor architectures that are supported by certain operating systems. |
| [OverridableToolbar](Toolbars.OverridableToolbar.md) | Types of built-in toolbars that you can use the Toolbars.IOverridableToolbar interface to override. |
| [OverrideTextureCompression](Build.OverrideTextureCompression.md) | Sets which texture compression override to use when importing assets. |
| [PackageSource](PackageManager.PackageSource.md) | This enumeration indicates the source from which a package was installed. |
| [PauseState](PauseState.md) | Enumeration specifying the current pause state of the Editor.Additional resources: PlayModeStateChange, EditorApplication.pauseStateChanged, EditorApplication.isPaused. |
| [PivotMode](PivotMode.md) | Where is the tool handle placed. |
| [PivotRotation](PivotRotation.md) | How is the tool handle oriented. |
| [PlayerConnectionInitiateMode](PlayerConnectionInitiateMode.md) | Describes how the player connects to the Editor. |
| [PlayModeStateChange](PlayModeStateChange.md) | Enumeration specifying a change in the Editor's play mode state.Additional resources: PauseState, EditorApplication.playModeStateChanged, EditorApplication.isPlaying. |
| [PrefabAssetType](PrefabAssetType.md) | Enum indicating the type of Prefab Asset, such as Regular, Model and Variant. |
| [PrefabInstanceStatus](PrefabInstanceStatus.md) | Enum with status about whether a Prefab instance is properly connected to its asset. |
| [PrefabOverridesOptions](PrefabOverridesOptions.md) | Flags that can be used to control which overrides shoud be kept or cleared when using ReplacePrefabAssetOfPrefabInstance. |
| [PrefabUnpackMode](PrefabUnpackMode.md) | Enum used to determine how a Prefab should be unpacked. |
| [PreprocessorOverride](PreprocessorOverride.md) | This enum is now obsolete. Unity always uses the Caching Shader Preprocessor. |
| [ProbeBakeRequestOutput](LightTransport.ProbeBakeRequestOutput.md) | A bitmask that describes the outputs to bake for a probe request. |
| [ProcessEvent](MPE.ProcessEvent.md) | Enum that represents the events a RoleProvider can receive. |
| [ProcessLevel](MPE.ProcessLevel.md) | The type of the current process. It can be a Unity master instance, or a secondary instance connected to the master. |
| [ProcessState](MPE.ProcessState.md) | Describes the state of a specifc UnityEditor process. |
| [ProfileCaptureOptions](Build.Content.ProfileCaptureOptions.md) | Options for filtering captured profile events using the ContentBuildInterface.BeginProfileCapture and ContentBuildInterface.EndProfileCapture APIs. |
| [ProfileEventType](Build.Content.ProfileEventType.md) | Options for labelling captured profile events using the ContentBuildInterface.BeginProfileCapture and ContentBuildInterface.EndProfileCapture APIs. |
| [ProfilerModuleChartType](Unity.Profiling.Editor.ProfilerModuleChartType.md) | Options for a Profiler module’s chart type. |
| [PropertyDatabaseType](Search.PropertyDatabaseType.md) | An enum representing the type of data stored in a record. |
| [ProvisioningProfileType](ProvisioningProfileType.md) | The type of the iOS provisioning profile if manual signing is used. |
| [QueryNodeType](Search.QueryNodeType.md) | Options for representing the query node types. |
| [ReferencesOptions](Compilation.ReferencesOptions.md) | Options to control the Unity References to other assembly definition files that Unity uses during compilation. |
| [RefreshFlags](Search.RefreshFlags.md) | Refresh flags are used to indicate why search view needs to be refreshed or updated. |
| [RemoveAssetOptions](RemoveAssetOptions.md) | Options for removing assets |
| [RenderPickingType](RenderPickingType.md) | Specifies the type of a render picking callback. |
| [RepaintFlags](TerrainTools.RepaintFlags.md) | Flags that indicate what to repaint on the Terrain tools. |
| [RequestScriptCompilationOptions](Compilation.RequestScriptCompilationOptions.md) | Options for specifying the behavior of CompilationPipeline.RequestScriptCompilation. |
| [ResizerDirection](Experimental.GraphView.ResizerDirection.md) | Enum that specifies in which direction to resize the element. |
| [ResolveMethod](VersionControl.ResolveMethod.md) | How assets should be resolved. |
| [RevertMode](VersionControl.RevertMode.md) | Defines the behaviour of the version control revert methods. |
| [ScriptCallOptimizationLevel](ScriptCallOptimizationLevel.md) | Script call optimization level. |
| [ScriptCompilationOptions](Build.Player.ScriptCompilationOptions.md) | Script compilation options. |
| [ScriptingImplementation](ScriptingImplementation.md) | Scripting implementation (backend). |
| [SculptIndex](TerrainTools.SculptIndex.md) | The index at which you should place the sculpt tools in the Terrain Tools overlay. |
| [SearchColumnFlags](Search.SearchColumnFlags.md) | Search column flags are used to set multiple states. |
| [SearchDocumentFlags](Search.SearchDocumentFlags.md) | Search document flags are used by the indexing system to provide additional information of an indexed document, like its source. |
| [SearchEngineScope](SearchService.SearchEngineScope.md) | An enumeration that contains the available search engine scopes. |
| [SearchExpressionEvaluationHints](Search.SearchExpressionEvaluationHints.md) | Hints provided to the SearchExpression runtime to specify how a certain SearchExpressionEvaluatorAttribute should be executed. |
| [SearchExpressionKeyword](Search.SearchExpressionKeyword.md) | Enum contaning all keywords used as configuration parameter in builtin evaluator of SearchExpression. |
| [SearchExpressionType](Search.SearchExpressionType.md) | Type used to characterize an expression. An expression might have multiple types. For example a Set is also an iterable. A keyword is also considered a string value. SearchExpressionType can be used with SearchExpressionEvaluatorAttribute to describe the parameter list of an evaluator. |
| [SearchFlags](Search.SearchFlags.md) | Search options used to fetch items. Mostly with SearchContext to specify how a search should be handled. |
| [SearchItemOptions](Search.SearchItemOptions.md) | Indicates how the search item description needs to be formatted when presented to the user. |
| [SearchPropositionFlags](Search.SearchPropositionFlags.md) | The search proposition flags are used to give additional context to the search proposition. |
| [SearchQueryErrorType](Search.SearchQueryErrorType.md) | Enum representing the possible types of query errors. |
| [SelectionMode](SelectionMode.md) | Determine the selection returned by Selection.GetTransforms. |
| [SemanticMergeMode](SemanticMergeMode.md) | Behavior of semantic merge. |
| [SerializedPropertyNumericType](SerializedPropertyNumericType.md) | Returns the precise type for Integer or Floating point properties. |
| [SerializedPropertyType](SerializedPropertyType.md) | Represents the type of a SerializedProperty. |
| [SettingsScope](SettingsScope.md) | Sets the scope of a SettingsProvider. The Scope determines where it appears in the UI. For example, whether it appears with the Project settings in the Settings window, or in the Preferences window, or in both windows. |
| [ShaderCompilerMessageSeverity](Rendering.ShaderCompilerMessageSeverity.md) | Indicates the severity of a message returned by the Unity Shader Compiler. |
| [ShaderCompilerPlatform](Rendering.ShaderCompilerPlatform.md) | Shader compiler used to generate player data shader variants. |
| [ShaderPrecisionModel](ShaderPrecisionModel.md) | Options for the shader precision model. |
| [ShaderQuality](Rendering.ShaderQuality.md) | Shader quality preset. |
| [ShaderRequirements](Rendering.ShaderRequirements.md) | Shader features required by a specific shader. Features are bit flags. |
| [ShaderType](Rendering.ShaderType.md) | Identifies the stage in the rendering pipeline. |
| [ShortcutModifiers](ShortcutManagement.ShortcutModifiers.md) | Represents modifier keys for use in a shortcut binding. |
| [ShortcutStage](ShortcutManagement.ShortcutStage.md) | Represents the stage at which a shortcut action was invoked. |
| [ShowDetailsOptions](Search.ShowDetailsOptions.md) | Defines what details are shown in the preview inspector panel for the search view. |
| [SpriteImportMode](SpriteImportMode.md) | Texture importer modes for Sprite import. |
| [SpritePackerMode](SpritePackerMode.md) | Sprite Packer mode for the current project. |
| [StandaloneBuildSubtarget](StandaloneBuildSubtarget.md) | Options for the desktop platform subtarget type. |
| [StaticEditorFlags](StaticEditorFlags.md) | Describes which Unity systems consider the GameObject as static, and include the GameObject in their precomputations in the Unity Editor. |
| [StatusCode](PackageManager.StatusCode.md) | This enumeration represents the status of a Package Manager operation. |
| [StatusQueryOptions](StatusQueryOptions.md) | Options for querying the version control system status of a file. |
| [StereoRenderingPath](StereoRenderingPath.md) | Enum used to specify what stereo rendering path to use. |
| [StickyNoteChange](Experimental.GraphView.StickyNoteChange.md) | Enum that specifies the type of change to the [StickyNote]. |
| [StickyNoteFontSize](Experimental.GraphView.StickyNoteFontSize.md) | Enum used to describe the font size used by the [StickyNote]. |
| [StickyNoteTheme](Experimental.GraphView.StickyNoteTheme.md) | Enum used to describe the visual theme used by the [StickyNote]. |
| [StrippingLevel](StrippingLevel.md) | Managed code stripping level. |
| [SubmitResult](VersionControl.SubmitResult.md) | The status of an operation returned by the VCS. |
| [SVGType](Unity.VectorGraphics.Editor.SVGType.md) | An enum describing how SVG files are imported. |
| [TemplateInstantiationMode](SceneTemplate.TemplateInstantiationMode.md) | An enumeration of options for handling a Scene dependency Asset when you instantiate a SceneTemplateAsset. |
| [TerrainBrushPreviewMode](TerrainTools.TerrainBrushPreviewMode.md) | Enum to specify whether DrawBrushPreview previews the source render texture or the destination render texture of a PaintContext. |
| [TerrainCategory](TerrainTools.TerrainCategory.md) | A category with which to define tools that inherit from the ITerrainPaintToolWithOverlays interface. |
| [TerrainDetailMeshRenderMode](TerrainDetailMeshRenderMode.md) | Options for determining the render mode of the mesh detail. |
| [TessellationMode](Unity.VectorGraphics.Editor.TessellationMode.md) | An enum describing how the SVG file will be tessellated. |
| [TextCursorPlacement](Search.TextCursorPlacement.md) | Where to place the cursor in the text. (see ISearchView.SetSearchText). |
| [TextureCompressionFormat](TextureCompressionFormat.md) | Options for the compressed texture formats that are available on the target build platform. |
| [TextureCompressionQuality](TextureCompressionQuality.md) | Compression Quality. |
| [TextureImporterAlphaSource](TextureImporterAlphaSource.md) | Select how the alpha of the imported texture is generated. |
| [TextureImporterCompression](TextureImporterCompression.md) | Select the kind of compression you want for your texture. |
| [TextureImporterCubemapConvolution](TextureImporterCubemapConvolution.md) | Defines Cubemap convolution mode. |
| [TextureImporterFormat](TextureImporterFormat.md) | Imported texture format for TextureImporter. |
| [TextureImporterGenerateCubemap](TextureImporterGenerateCubemap.md) | Cubemap generation mode for TextureImporter. |
| [TextureImporterMipFilter](TextureImporterMipFilter.md) | Mip map filter for TextureImporter. |
| [TextureImporterNormalFilter](TextureImporterNormalFilter.md) | Normal map filtering mode for TextureImporter. |
| [TextureImporterNPOTScale](TextureImporterNPOTScale.md) | Scaling mode for non power of two textures in TextureImporter. |
| [TextureImporterRGBMMode](TextureImporterRGBMMode.md) | RGBM encoding mode for HDR textures in TextureImporter. |
| [TextureImporterShape](TextureImporterShape.md) | The shape of the imported texture. |
| [TextureImporterSingleChannelComponent](TextureImporterSingleChannelComponent.md) | Selects which Color/Alpha channel Single Channel Textures uses. |
| [TextureImporterSwizzle](TextureImporterSwizzle.md) | Options for where texture color channel data comes from in the TextureImporter. |
| [TextureImporterType](TextureImporterType.md) | Select this to set basic parameters depending on the purpose of your texture. |
| [TextureResizeAlgorithm](TextureResizeAlgorithm.md) | For Texture to be scaled down choose resize algorithm. ( Applyed only when Texture dimension is bigger than Max Size ). |
| [Tool](Tool.md) | Which tool is active in the editor. |
| [TouchPhase](DeviceSimulation.TouchPhase.md) | Indicates where in its lifecycle a given touch is. |
| [TransitionInterruptionSource](Animations.TransitionInterruptionSource.md) | Which AnimatorState transitions can interrupt the Transition. |
| [TreeViewSelectionOptions](IMGUI.Controls.TreeViewSelectionOptions.md) | Enum used by the TreeView.SetSelection method. |
| [tvOSSdkVersion](tvOSSdkVersion.md) | Supported tvOS SDK versions. |
| [UIOrientation](UIOrientation.md) | Default mobile device orientation. |
| [VertexChannelCompressionFlags](VertexChannelCompressionFlags.md) | Use these enum flags to specify which elements of a vertex to compress. |
| [VideoBitrateMode](VideoBitrateMode.md) | Bit rate after the clip is transcoded. |
| [VideoCodec](VideoCodec.md) | Choose the video codec to use to import video clips. |
| [VideoDeinterlaceMode](VideoDeinterlaceMode.md) | Describes how the fields in the image, if any, should be interpreted. |
| [VideoEncodeAspectRatio](VideoEncodeAspectRatio.md) | Methods to compensate for aspect ratio discrepancies between the source resolution and the wanted encoding size. |
| [VideoEncodingProfile](VideoEncodingProfile.md) | Use the options in this enumeration to change the encoder profile. |
| [VideoResizeMode](VideoResizeMode.md) | How the video clip's images will be resized during transcoding. |
| [VideoSpatialQuality](VideoSpatialQuality.md) | Controls the imported clip's internal resize to save space at the cost of blurrier images. |
| [ViewTool](ViewTool.md) | Enum for Tools.viewTool. |
| [VisibleObjects](SearchService.VisibleObjects.md) | A bit field that contains the different categories of object that the object selector window can display. |
| [VisionOSSdkVersion](VisionOSSdkVersion.md) | Supported VisionOS SDK versions. |
| [WebGLClientBrowserType](WebGLClientBrowserType.md) | An enum containing the supported client web browsers. |
| [WebGLCompressionFormat](WebGLCompressionFormat.md) | An enum containing different compression types. |
| [WebGLDebugSymbolMode](WebGLDebugSymbolMode.md) | An enum containing different modes for debug symbols. |
| [WebGLExceptionSupport](WebGLExceptionSupport.md) | Options for Exception support in WebGL. |
| [WebGLLinkerTarget](WebGLLinkerTarget.md) | The build format options available when building to WebGL. |
| [WebGLMemoryGrowthMode](WebGLMemoryGrowthMode.md) | An enum containing different memory growth modes. |
| [WebGLPowerPreference](WebGLPowerPreference.md) | An enum containing different power preference hints for the WebGL context. |
| [WebGLTextureSubtarget](WebGLTextureSubtarget.md) | Compressed texture format for target build platform. |
| [WebGLWasmArithmeticExceptions](WebGLWasmArithmeticExceptions.md) | An enum containing different trapping modes for WebAssembly code. |
| [WindowsBuildAndRunDeployTarget](WindowsBuildAndRunDeployTarget.md) | Specifies which Windows device to deploy and launch the Windows app on when using Build and Run from the Editor. |
| [WindowsGamepadBackendHint](WindowsGamepadBackendHint.md) | Specifies the desired Windows API to be used for input. |
| [WSABuildAndRunDeployTarget](WSABuildAndRunDeployTarget.md) | Specifies the Windows device to deploy and launch the UWP app on when using Build and Run from the Editor. |
| [WSABuildType](WSABuildType.md) | Build configurations for Windows Store Visual Studio solutions. |
| [WSAUWPBuildType](WSAUWPBuildType.md) | Determines the output build type when building to Universal Windows Platform. |
| [XcodeBuildConfig](XcodeBuildConfig.md) | Build configurations for the Xcode project Unity generates. |
