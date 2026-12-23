---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.html"
source_sha256: 5a8f7d20eaa05b8531da15a3b4dda70d6119ec4154ea6b56087075494a4b81e2
---

# AssetDatabase

class in
UnityEditor

## Declaration

```csharp

```

### Description

An Interface for accessing assets and performing operations on assets.

### Static Properties

| Property | Description |
| --- | --- |
| [ActiveRefreshImportMode](AssetDatabase.ActiveRefreshImportMode.md) | The refresh import mode that the Asset Database uses to import assets. |
| [DesiredWorkerCount](AssetDatabase.DesiredWorkerCount.md) | The number of import worker processes the asset pipeline aims to maintain during an Asset Database refresh. |
| [GlobalArtifactDependencyVersion](AssetDatabase.GlobalArtifactDependencyVersion.md) | Changes during Refresh if anything has changed that can invalidate any artifact. |
| [GlobalArtifactProcessedVersion](AssetDatabase.GlobalArtifactProcessedVersion.md) | Changes whenever a new artifact is added to the artifact database. |
| [onImportPackageItemsCompleted](AssetDatabase-onImportPackageItemsCompleted.md) | Callback raised whenever a package import successfully completes that lists the items selected to be imported. |

### Static Methods

| Method | Description |
| --- | --- |
| [AddObjectToAsset](AssetDatabase.AddObjectToAsset.md) | Adds objectToAdd to an existing asset at path. |
| [AllowAutoRefresh](AssetDatabase.AllowAutoRefresh.md) | Decrements an internal counter which Unity uses to determine whether to allow automatic AssetDatabase refreshing behavior. |
| [AssetPathExists](AssetDatabase.AssetPathExists.md) | Check whether an asset exists at the given path in the database. |
| [AssetPathToGUID](AssetDatabase.AssetPathToGUID.md) | Get the GUID for the asset at path. |
| [CanConnectToCacheServer](AssetDatabase.CanConnectToCacheServer.md) | Checks the availability of the Cache Server. |
| [CanOpenAssetInEditor](AssetDatabase.CanOpenAssetInEditor.md) | Checks if Unity can open an asset in the Editor. |
| [CanOpenForEdit](AssetDatabase.CanOpenForEdit.md) | Query whether an Asset file can be opened for editing in version control and is not exclusively locked by another user or otherwise unavailable. |
| [ClearImporterOverride](AssetDatabase.ClearImporterOverride.md) | Clears the importer override for the asset. |
| [ClearLabels](AssetDatabase.ClearLabels.md) | Removes all labels attached to an asset. |
| [CloseCacheServerConnection](AssetDatabase.CloseCacheServerConnection.md) | Closes an active cache server connection. If no connection is active, then it does nothing. |
| [Contains](AssetDatabase.Contains.md) | Checks whether a given object is an asset. |
| [CopyAsset](AssetDatabase.CopyAsset.md) | Duplicates the asset at path and stores it at newPath. |
| [CopyAssets](AssetDatabase.CopyAssets.md) | Duplicates assets in paths and stores them in newPaths. |
| [CreateAsset](AssetDatabase.CreateAsset.md) | Creates a new asset in a native Unity format. |
| [CreateFolder](AssetDatabase.CreateFolder.md) | Creates a new folder, in the specified parent folder.The parent folder string must start with the "Assets" folder, and all folders within the parent folder string must already exist. For example, when specifying "Assets/ParentFolder1/Parentfolder2/", the new folder will be created in "ParentFolder2" only if ParentFolder1 and ParentFolder2 already exist. |
| [DeleteAsset](AssetDatabase.DeleteAsset.md) | Deletes the specified asset or folder. |
| [DeleteAssets](AssetDatabase.DeleteAssets.md) | Lets you delete multiple assets or folders at once with performance benefits under version control. |
| [DisallowAutoRefresh](AssetDatabase.DisallowAutoRefresh.md) | Increments an internal counter which Unity uses to determine whether to allow automatic AssetDatabase refreshing behavior. |
| [EntityIdsToGUIDs](AssetDatabase.EntityIdsToGUIDs.md) | Sets a NativeArray of UnityEditor.GUIDs for every valid EntityId that is an asset. |
| [ExportPackage](AssetDatabase.ExportPackage.md) | Exports the assets identified by assetPathNames to a unitypackage file in fileName. |
| [ExtractAsset](AssetDatabase.ExtractAsset.md) | Creates an external Asset from an object (such as a Material) by extracting it from within an imported asset (such as an FBX file). |
| [FindAssetGUIDs](AssetDatabase.FindAssetGUIDs.md) | Searches the asset database with a filter string and returns an array of GUIDs. |
| [FindAssets](AssetDatabase.FindAssets.md) | Search the asset database using the search filter string. |
| [ForceReserializeAssets](AssetDatabase.ForceReserializeAssets.md) | Forcibly load and re-serialize the given assets, flushing any outstanding data changes to disk. |
| [ForceToDesiredWorkerCount](AssetDatabase.ForceToDesiredWorkerCount.md) | Forces the Editor to use the desired amount of worker processes by either spawning new worker processes or shutting down idle worker processes. |
| [GenerateUniqueAssetPath](AssetDatabase.GenerateUniqueAssetPath.md) | Creates a new unique path for an asset. |
| [GetAllAssetBundleNames](AssetDatabase.GetAllAssetBundleNames.md) | Obtain all the AssetBundle names registered in the Asset Database. |
| [GetAssetBundleDependencies](AssetDatabase.GetAssetBundleDependencies.md) | Given an assetBundleName, returns the list of AssetBundles that it depends on. |
| [GetAssetDependencyHash](AssetDatabase.GetAssetDependencyHash.md) | Returns the hash of all the dependencies of an asset. |
| [GetAssetOrScenePath](AssetDatabase.GetAssetOrScenePath.md) | Returns the path name relative to the project folder where the asset or scene is stored. |
| [GetAssetPath](AssetDatabase.GetAssetPath.md) | Returns the path name relative to the project folder where the asset is stored. |
| [GetAssetPathFromTextMetaFilePath](AssetDatabase.GetAssetPathFromTextMetaFilePath.md) | Gets the path to the asset file associated with a text .meta file. |
| [GetAssetPathsFromAssetBundle](AssetDatabase.GetAssetPathsFromAssetBundle.md) | Returns an array containing the paths of all assets marked with the specified AssetBundle name. |
| [GetAssetPathsFromAssetBundleAndAssetName](AssetDatabase.GetAssetPathsFromAssetBundleAndAssetName.md) | Get the Asset paths for all Assets tagged with assetBundleName and named assetName. |
| [GetAvailableImporters](AssetDatabase.GetAvailableImporters.md) | Gets the importer types associated with a given Asset path. |
| [GetCachedIcon](AssetDatabase.GetCachedIcon.md) | Retrieves the cached icon for the asset at the given path, without loading the asset. This is the icon shown in the Project window list view. |
| [GetCacheServerAddress](AssetDatabase.GetCacheServerAddress.md) | Gets the IP address of the Cache Server in Editor Settings. |
| [GetCacheServerEnableDownload](AssetDatabase.GetCacheServerEnableDownload.md) | Gets the Cache Server Download option from Editor Settings. |
| [GetCacheServerEnableUpload](AssetDatabase.GetCacheServerEnableUpload.md) | Gets the Cache Server Upload option from Editor Settings. |
| [GetCacheServerNamespacePrefix](AssetDatabase.GetCacheServerNamespacePrefix.md) | Gets the Cache Server Namespace prefix set in Editor Settings. |
| [GetCacheServerPort](AssetDatabase.GetCacheServerPort.md) | Gets the Port number of the Cache Server in Editor Settings. |
| [GetCurrentCacheServerIp](AssetDatabase.GetCurrentCacheServerIp.md) | Gets the IP address of the Cache Server currently in use by the Editor. |
| [GetDefaultImporter](AssetDatabase.GetDefaultImporter.md) | Returns the Default Importer associated with the asset located at the supplied path. When no Importer override is set, then the default importer is used. Additional resources: AssetDatabase.GetImporterOverride, AssetDatabase.ClearImporterOverride. |
| [GetDependencies](AssetDatabase.GetDependencies.md) | Returns an array of all the assets that are dependencies of the asset at the specified pathName.Note: GetDependencies() gets the Assets that are referenced by other Assets. For example, a Scene could contain many GameObjects with a Material attached to them. In this case, GetDependencies() will return the path to the Material Assets, but not the GameObjects as those are not Assets on your disk. |
| [GetImplicitAssetBundleName](AssetDatabase.GetImplicitAssetBundleName.md) | Returns the name of the AssetBundle that a given asset belongs to. |
| [GetImplicitAssetBundleVariantName](AssetDatabase.GetImplicitAssetBundleVariantName.md) | Returns the name of the AssetBundle Variant that a given asset belongs to. |
| [GetImporterOverride](AssetDatabase.GetImporterOverride.md) | Returns the type of the override importer. |
| [GetImporterType](AssetDatabase.GetImporterType.md) | Returns the type of importer associated with an asset without loading the asset. |
| [GetImporterTypes](AssetDatabase.GetImporterTypes.md) | Returns the types of importers associated with the specified array of assets, without loading those assets. |
| [GetLabels](AssetDatabase.GetLabels.md) | Obtains all labels of a given asset. |
| [GetMainAssetTypeAtPath](AssetDatabase.GetMainAssetTypeAtPath.md) | Obtains the type of the main asset object. |
| [GetMainAssetTypeFromGUID](AssetDatabase.GetMainAssetTypeFromGUID.md) | Obtains the type of the main object of a given asset. |
| [GetScriptableObjectsWithMissingScriptCount](AssetDatabase.GetScriptableObjectsWithMissingScriptCount.md) | Checks how many unloadable ScriptableObject instances are present in the specified asset. |
| [GetSubFolders](AssetDatabase.GetSubFolders.md) | Obtains the subdirectories of a given directory in the Assets folder. |
| [GetTextMetaFilePathFromAssetPath](AssetDatabase.GetTextMetaFilePathFromAssetPath.md) | Gets the path to the text .meta file associated with an asset. |
| [GetTypeFromPathAndFileID](AssetDatabase.GetTypeFromPathAndFileID.md) | Gets an object's type from an Asset path and a local file identifier. |
| [GetUnusedAssetBundleNames](AssetDatabase.GetUnusedAssetBundleNames.md) | Obtains any unused AssetBundle names in the Asset Database. |
| [GUIDFromAssetPath](AssetDatabase.GUIDFromAssetPath.md) | Get the GUID for the asset at path. |
| [GUIDToAssetPath](AssetDatabase.GUIDToAssetPath.md) | Gets the corresponding asset path for the supplied GUID, or an empty string if the GUID can't be found. |
| [ImportAsset](AssetDatabase.ImportAsset.md) | Import asset at path. |
| [ImportPackage](AssetDatabase.ImportPackage.md) | Imports the package at packagePath into the current project. |
| [IsAssetImportWorkerProcess](AssetDatabase.IsAssetImportWorkerProcess.md) | Determines whether the current process is an Asset Import Worker process. |
| [IsCacheServerEnabled](AssetDatabase.IsCacheServerEnabled.md) | Checks whether the Cache Server is enabled in Project Settings. |
| [IsConnectedToCacheServer](AssetDatabase.IsConnectedToCacheServer.md) | Checks connection status of the Cache Server. |
| [IsDirectoryMonitoringEnabled](AssetDatabase.IsDirectoryMonitoringEnabled.md) | Reports whether Directory Monitoring is enabled. |
| [IsForeignAsset](AssetDatabase.IsForeignAsset.md) | Determines whether a given asset is an external asset, also known as a foreign asset. |
| [IsMainAsset](AssetDatabase.IsMainAsset.md) | Checks whether the asset is a main asset in the Project window. |
| [IsMainAssetAtPathLoaded](AssetDatabase.IsMainAssetAtPathLoaded.md) | Checks whether the main asset object at assetPath is loaded in memory. |
| [IsMetaFileOpenForEdit](AssetDatabase.IsMetaFileOpenForEdit.md) | Query whether an asset's metadata (.meta) file is open for edit in version control. |
| [IsNativeAsset](AssetDatabase.IsNativeAsset.md) | Determines whether the asset is a native asset. |
| [IsOpenForEdit](AssetDatabase.IsOpenForEdit.md) | Query whether an Asset file is open for editing in version control. |
| [IsSubAsset](AssetDatabase.IsSubAsset.md) | Checks whether the asset is part of another asset. |
| [IsValidFolder](AssetDatabase.IsValidFolder.md) | Given a path to a folder, returns true if it exists, false otherwise. |
| [LoadAllAssetRepresentationsAtPath](AssetDatabase.LoadAllAssetRepresentationsAtPath.md) | Obtains all sub-assets at assetPath. |
| [LoadAllAssetsAtPath](AssetDatabase.LoadAllAssetsAtPath.md) | Obtains an array of all assets at assetPath. |
| [LoadAssetAtPath](AssetDatabase.LoadAssetAtPath.md) | Retrieves the first asset object of type type at given path assetPath. |
| [LoadAssetByGUID](AssetDatabase.LoadAssetByGUID.md) | Loads an asset object of type type by given GUID assetGUID. |
| [LoadMainAssetAtPath](AssetDatabase.LoadMainAssetAtPath.md) | Obtains the main asset object at assetPath. |
| [LoadObjectAsync](AssetDatabase.LoadObjectAsync.md) | Loads a specific Object and its dependencies from an Asset file asynchronously. |
| [MakeEditable](AssetDatabase.MakeEditable.md) | Makes a file open for editing in version control. |
| [MoveAsset](AssetDatabase.MoveAsset.md) | Move an asset file (or folder) from one folder to another. |
| [MoveAssetsToTrash](AssetDatabase.MoveAssetsToTrash.md) | Lets you move multiple assets or folders to trash at once with performance benefits under version control. |
| [MoveAssetToTrash](AssetDatabase.MoveAssetToTrash.md) | Moves the specified asset or folder to the OS trash. |
| [OpenAsset](AssetDatabase.OpenAsset.md) | Opens the asset with associated application. |
| [Refresh](AssetDatabase.Refresh.md) | Import any changed assets. |
| [RefreshSettings](AssetDatabase.RefreshSettings.md) | Apply pending Editor Settings changes to the Asset pipeline. |
| [RegisterCustomDependency](AssetDatabase.RegisterCustomDependency.md) | Allows you to register a custom dependency that Assets can be dependent on. If you register a custom dependency, and specify that an Asset is dependent on it, then the Asset will get re-imported if the custom dependency changes. |
| [ReleaseCachedFileHandles](AssetDatabase.ReleaseCachedFileHandles.md) | Calling this function will release file handles internally cached by Unity. This allows modifying asset or meta files safely thus avoiding potential file sharing IO errors. |
| [RemoveAssetBundleName](AssetDatabase.RemoveAssetBundleName.md) | Remove the AssetBundle name from the Asset Database. |
| [RemoveObjectFromAsset](AssetDatabase.RemoveObjectFromAsset.md) | Removes object from its asset (Additional resources: AssetDatabase.AddObjectToAsset). |
| [RemoveScriptableObjectsWithMissingScript](AssetDatabase.RemoveScriptableObjectsWithMissingScript.md) | Removes any ScriptableObject instances from the given asset file which cannot be loaded because their scripts could not be found. |
| [RemoveUnusedAssetBundleNames](AssetDatabase.RemoveUnusedAssetBundleNames.md) | Remove all the unused AssetBundle names in the Asset Database. |
| [RenameAsset](AssetDatabase.RenameAsset.md) | Rename an asset file. |
| [ResetCacheServerReconnectTimer](AssetDatabase.ResetCacheServerReconnectTimer.md) | Resets the internal cache server connection reconnect timer values. The default delay timer value is 1 second, and the max delay value is 5 minutes. Everytime a connection attempt fails it will double the delay timer value, until a maximum time of the max value. |
| [SaveAssetIfDirty](AssetDatabase.SaveAssetIfDirty.md) | Writes all unsaved changes to the specified asset to disk. |
| [SaveAssets](AssetDatabase.SaveAssets.md) | Writes all unsaved asset changes to disk. |
| [SetImporterOverride](AssetDatabase.SetImporterOverride.md) | Sets a specific importer to use for the asset. |
| [SetLabels](AssetDatabase.SetLabels.md) | Replaces the list of labels on an asset. |
| [SetMainObject](AssetDatabase.SetMainObject.md) | Specifies which object in the asset file should become the main object after the next import. |
| [StartAssetEditing](AssetDatabase.StartAssetEditing.md) | Pauses automatic asset import, allowing you to group several asset imports together into one larger import. |
| [StopAssetEditing](AssetDatabase.StopAssetEditing.md) | Ends the Asset Database's temporary paused state, allowing it to resume normal automatic imports. |
| [TryGetAssetFolderInfo](AssetDatabase.TryGetAssetFolderInfo.md) | Get AssetDatabase specific information about a folder. |
| [TryGetGUIDAndLocalFileIdentifier](AssetDatabase.TryGetGUIDAndLocalFileIdentifier.md) | Get the GUID and local file id from an object instance id. |
| [UnregisterCustomDependencyPrefixFilter](AssetDatabase.UnregisterCustomDependencyPrefixFilter.md) | Removes custom dependencies that match the prefixFilter. |
| [ValidateMoveAsset](AssetDatabase.ValidateMoveAsset.md) | Checks if an asset file can be moved from one folder to another. (Without actually moving the file). |
| [WriteImportSettingsIfDirty](AssetDatabase.WriteImportSettingsIfDirty.md) | Writes the import settings to disk. |

### Events

| Event | Description |
| --- | --- |
| [cacheServerConnectionChanged](AssetDatabase-cacheServerConnectionChanged.md) | Unity raises this event when Cache Server connection is changed. |
| [importPackageCancelled](AssetDatabase-importPackageCancelled.md) | Callback raised whenever a package import is cancelled by the user. |
| [importPackageCompleted](AssetDatabase-importPackageCompleted.md) | Callback raised whenever a package import successfully completes. |
| [importPackageFailed](AssetDatabase-importPackageFailed.md) | Callback raised whenever a package import failed. |
| [importPackageStarted](AssetDatabase-importPackageStarted.md) | Callback raised whenever a package import starts. |

### Delegates

| Delegate | Description |
| --- | --- |
| [ImportPackageCallback](AssetDatabase.ImportPackageCallback.md) | Delegate to be called from AssetDatabase.ImportPackage callbacks. |
| [ImportPackageFailedCallback](AssetDatabase.ImportPackageFailedCallback.md) | Delegate to be called from AssetDatabase.ImportPackage callbacks. |
