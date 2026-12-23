---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.html"
source_sha256: a7db9cca0f06053a96b572da8e03d52fb8234c5a3d6e245b0aac1628ef362b7b
---

# EditorUtility

class in
UnityEditor

## Declaration

```csharp

```

### Description

Editor utility functions.

### Static Properties

| Property | Description |
| --- | --- |
| [activePlayModeTint](EditorUtility-activePlayModeTint.md) | The tint color that is currently applied the editor UI. |
| [scriptCompilationFailed](EditorUtility-scriptCompilationFailed.md) | True if there are any compilation error messages in the log. |

### Static Methods

| Method | Description |
| --- | --- |
| [ClearDefaultParentObject](EditorUtility.ClearDefaultParentObject.md) | Clears the default parent GameObject from either a specific Scene or the active Scene. |
| [ClearDirty](EditorUtility.ClearDirty.md) | Clear target's dirty flag. |
| [ClearProgressBar](EditorUtility.ClearProgressBar.md) | Removes the progress bar. |
| [CollectDeepHierarchy](EditorUtility.CollectDeepHierarchy.md) | Collect all objects in the hierarchy rooted at each of the given objects. |
| [CollectDependencies](EditorUtility.CollectDependencies.md) | Calculates and returns a list of all assets the assets listed in roots depend on. |
| [CompressCubemapTexture](EditorUtility.CompressCubemapTexture.md) | Compress a cubemap texture. |
| [CompressTexture](EditorUtility.CompressTexture.md) | Compress a texture. |
| [CopySerialized](EditorUtility.CopySerialized.md) | Copies all serialized properties of a Unity Object from one object to another. |
| [CopySerializedIfDifferent](EditorUtility.CopySerializedIfDifferent.md) | Copy all settings of a Unity Object to a second Object if they differ. |
| [CopySerializedManagedFieldsOnly](EditorUtility.CopySerializedManagedFieldsOnly.md) | Copies the serializable fields from one managed object to another. |
| [CreateGameObjectWithHideFlags](EditorUtility.CreateGameObjectWithHideFlags.md) | Creates a game object with HideFlags and specified components. |
| [DisplayCancelableProgressBar](EditorUtility.DisplayCancelableProgressBar.md) | Displays or updates a progress bar that has a cancel button. |
| [DisplayDialog](EditorUtility.DisplayDialog.md) | This method displays a modal dialog. |
| [DisplayDialogComplex](EditorUtility.DisplayDialogComplex.md) | Displays a modal dialog with three buttons. |
| [DisplayPopupMenu](EditorUtility.DisplayPopupMenu.md) | Displays a popup menu. |
| [DisplayProgressBar](EditorUtility.DisplayProgressBar.md) | Displays or updates a progress bar. |
| [EntityIdToObject](EditorUtility.EntityIdToObject.md) | Translates an EntityId to a reference to an object. |
| [FocusProjectWindow](EditorUtility.FocusProjectWindow.md) | Brings the project window to the front and focuses it. |
| [FormatBytes](EditorUtility.FormatBytes.md) | Returns a text for a number of bytes. |
| [GetDirtyCount](EditorUtility.GetDirtyCount.md) | Returns an integer that indicates the number of times the specified object's serialized properties have changed. |
| [GetObjectEnabled](EditorUtility.GetObjectEnabled.md) | Is the object enabled (0 disabled, 1 enabled, -1 has no enabled button). |
| [IsDirty](EditorUtility.IsDirty.md) | Gets a boolean value that indicates whether the specified object has changed since the last time it was saved. |
| [IsPersistent](EditorUtility.IsPersistent.md) | Determines if an object is stored on disk. |
| [IsRunningUnderCPUEmulation](EditorUtility.IsRunningUnderCPUEmulation.md) | Gets a boolean value. This value indicates whether your CPU is unable to execute Unity natively and is running an emulated version. |
| [IsUnityExtensionsInitialized](EditorUtility.IsUnityExtensionsInitialized.md) | Returns a boolean value which represents the state of initialization of Unity extensions. |
| [IsValidUnityYAML](EditorUtility.IsValidUnityYAML.md) | Returns true if the provided string can be parsed as YAML. |
| [NaturalCompare](EditorUtility.NaturalCompare.md) | Human-like sorting. |
| [OpenFilePanel](EditorUtility.OpenFilePanel.md) | Displays the "open file" dialog and returns the selected path name. |
| [OpenFilePanelWithFilters](EditorUtility.OpenFilePanelWithFilters.md) | Displays the "open file" dialog and returns the selected path name. |
| [OpenFolderPanel](EditorUtility.OpenFolderPanel.md) | Displays the "open folder" dialog and returns the selected path name. |
| [OpenPropertyEditor](EditorUtility.OpenPropertyEditor.md) | Open properties editor for an Object. |
| [RequestScriptReload](EditorUtility.RequestScriptReload.md) | The Unity Editor reloads script assemblies asynchronously on the next frame. This resets the state of all the scripts, but Unity does not compile any code that has changed since the previous compilation. |
| [RevealInFinder](EditorUtility.RevealInFinder.md) | Opens a Finder window (macOS) or File Explorer window (Microsoft Windows) and points it to the specified file. |
| [SaveFilePanel](EditorUtility.SaveFilePanel.md) | Displays the "save file" dialog and returns the selected path name. |
| [SaveFilePanelInProject](EditorUtility.SaveFilePanelInProject.md) | Displays the "save file" dialog in the Assets folder of the project and returns the selected path name. |
| [SaveFolderPanel](EditorUtility.SaveFolderPanel.md) | Displays the "save folder" dialog and returns the selected path name. |
| [SetCameraAnimateMaterials](EditorUtility.SetCameraAnimateMaterials.md) | Sets this camera to allow animation of materials in the Editor. |
| [SetCameraAnimateMaterialsTime](EditorUtility.SetCameraAnimateMaterialsTime.md) | Sets the global time for this camera to use when rendering. |
| [SetCustomDiffTool](EditorUtility.SetCustomDiffTool.md) | Set custom diff tool settings. |
| [SetDefaultParentObject](EditorUtility.SetDefaultParentObject.md) | Sets the default parent object for the active Scene. |
| [SetDirty](EditorUtility.SetDirty.md) | Marks target object as dirty. |
| [SetObjectEnabled](EditorUtility.SetObjectEnabled.md) | Set the enabled state of the object. |
| [SetSelectedRenderState](EditorUtility.SetSelectedRenderState.md) | Set the Scene View selected display mode for this Renderer. |
| [UnloadUnusedAssetsImmediate](EditorUtility.UnloadUnusedAssetsImmediate.md) | Unloads assets that are not used. |
| [UpdateGlobalShaderProperties](EditorUtility.UpdateGlobalShaderProperties.md) | Updates the global shader properties to use when rendering. |
