---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.html"
source_sha256: 9da8362fbe650f4ed2b51644be1c6c42de607a58b513e399606035f3aed29edd
---

# Provider

class in
UnityEditor.VersionControl

## Declaration

```csharp

```

### Description

This class provides access to the version control API.

Note that the Version Control window is refreshed after every version control operation. This means that looping through multiple assets and doing an individual operation on each (i.e. Checkout) will be slower than passing an [AssetList](VersionControl.AssetList.md) containing all of the assets and performing a version control operation on it once.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("VC/Checkout")]
    public static void TestCheckout()
    {
        AssetList assets = new AssetList();
        assets.Add(new Asset("Assets/"));

        Task t = Provider.Checkout(assets, CheckoutMode.Both);
        t.Wait();
    }
}
```

Also note that Provider operations just execute the VCS commands, and do not automatically refresh the Version Control window. To update this window, use [Task.SetCompletionAction](VersionControl.Task.SetCompletionAction.md).

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("VC/ChangeSetMove")]
    static void ChangeSetMove()
    {
        AssetList assets = new AssetList();
        assets.Add(Provider.GetAssetByPath("Assets/testMaterial.mat"));
        Task task = Provider.ChangeSetMove(assets, "ChangeSetID");
        task.SetCompletionAction(CompletionAction.UpdatePendingWindow);
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [activeTask](VersionControl.Provider-activeTask.md) | Gets the currently executing task. |
| [enabled](VersionControl.Provider-enabled.md) | Returns true if the version control provider is enabled and a valid Unity Pro License was found. |
| [hasCheckoutSupport](VersionControl.Provider-hasCheckoutSupport.md) | This is true if the currently selected version control plugin supports the Checkout method. |
| [hasLockingSupport](VersionControl.Provider-hasLockingSupport.md) | This is true if the currently selected version control plugin supports the Lock and Unlock methods. |
| [hasRevertUnchangedSupport](VersionControl.Provider-hasRevertUnchangedSupport.md) | Checks whether the currently active version control provider supports the Revert Unchanged operation. |
| [isActive](VersionControl.Provider-isActive.md) | Returns true if a version control plugin has been selected and configured correctly. |
| [offlineReason](VersionControl.Provider-offlineReason.md) | Returns the reason for the version control provider being offline (if it is offline). |
| [onlineState](VersionControl.Provider-onlineState.md) | Returns the OnlineState of the version control provider. |
| [preCheckoutCallback](VersionControl.Provider-preCheckoutCallback.md) | User-supplied callback to be called before Version Control check out operation. |
| [preSubmitCallback](VersionControl.Provider-preSubmitCallback.md) | User-supplied callback to be called before Version Control Submit operation. |
| [requiresNetwork](VersionControl.Provider-requiresNetwork.md) | This is true if a network connection is required by the currently selected version control plugin to perform any action. |

### Static Methods

| Method | Description |
| --- | --- |
| [Add](VersionControl.Provider.Add.md) | Allows you to add files to version control via script. |
| [AddIsValid](VersionControl.Provider.AddIsValid.md) | Given a list of assets this function returns true if Provider.Add is a valid task to perform on at least one of the assets in the list. |
| [ChangeSetDescription](VersionControl.Provider.ChangeSetDescription.md) | Given a changeset only containing the changeset ID, this will start a task for quering the description of the changeset. |
| [ChangeSetMove](VersionControl.Provider.ChangeSetMove.md) | Move an Asset or a list of Assets from their current changeset to a new changeset. |
| [ChangeSets](VersionControl.Provider.ChangeSets.md) | Gets a list of pending changesets owned by the current user. |
| [ChangeSetStatus](VersionControl.Provider.ChangeSetStatus.md) | Retrieves a list of assets belonging to a changeset. |
| [Checkout](VersionControl.Provider.Checkout.md) | Checkout an asset or a list of assets from the version control system. |
| [CheckoutIsValid](VersionControl.Provider.CheckoutIsValid.md) | Given an asset or a list of assets this function returns true if Provider.Checkout is a valid task to perform on at least one of the given assets. |
| [ClearCache](VersionControl.Provider.ClearCache.md) | This will invalidate the cached state information for all assets. |
| [Delete](VersionControl.Provider.Delete.md) | Starts a task to delete an Asset or a list of Assets from the disk and from the version control system. |
| [DeleteChangeSets](VersionControl.Provider.DeleteChangeSets.md) | Starts a task that will attempt to delete the given changesets. |
| [DeleteChangeSetsIsValid](VersionControl.Provider.DeleteChangeSetsIsValid.md) | Tests if deleting the given changesets is a valid task to perform. |
| [DiffHead](VersionControl.Provider.DiffHead.md) | Starts a task for showing a diff of the given assets versus their head revision. |
| [DiffIsValid](VersionControl.Provider.DiffIsValid.md) | Returns true if starting a Diff task is a valid operation for at least one asset in the given AssetList. |
| [GetActiveConfigFields](VersionControl.Provider.GetActiveConfigFields.md) | Returns the configuration fields for the currently active version control plugin. |
| [GetActivePlugin](VersionControl.Provider.GetActivePlugin.md) | Gets the current, user selected verson control Plugin. |
| [GetAssetByGUID](VersionControl.Provider.GetAssetByGUID.md) | Returns version control information about an asset from a given GUID. |
| [GetAssetByPath](VersionControl.Provider.GetAssetByPath.md) | Returns the version control information about an asset. Can be used with "AssetList.Add" to add assets to a list for further version control actions. |
| [GetAssetListFromSelection](VersionControl.Provider.GetAssetListFromSelection.md) | Returns the version control information about the currently selected Assets. |
| [GetLatest](VersionControl.Provider.GetLatest.md) | Start a task for getting the latest version of an out of sync asset from the version control server. |
| [GetLatestIsValid](VersionControl.Provider.GetLatestIsValid.md) | The task tests the given asset list and returns true if Provider.GetLatest is valid operation for one or more assets. |
| [Incoming](VersionControl.Provider.Incoming.md) | Starts a task that queries the version control server for incoming changes. |
| [IncomingChangeSetAssets](VersionControl.Provider.IncomingChangeSetAssets.md) | Given an incoming changeset this will start a task to query the version control server for which assets are part of the changeset. |
| [IsOpenForEdit](VersionControl.Provider.IsOpenForEdit.md) | Returns true if an asset can be edited. |
| [Lock](VersionControl.Provider.Lock.md) | Attempt to lock an asset for exclusive editing. |
| [LockIsValid](VersionControl.Provider.LockIsValid.md) | Returns true if the Provider.Lock task can be executed on one or more assets from the given asset list. |
| [Merge](VersionControl.Provider.Merge.md) | Initiates a merge task to handle the merging of conflicting Assets. This invokes a merge tool, which you can set in the External Tools section of the Preferences window, on the conflicting Assets. When the merge task finishes, the AssetList only contains the Assets that the tool could merge. |
| [Move](VersionControl.Provider.Move.md) | Uses the version control plugin to move an asset from one path to another. |
| [Resolve](VersionControl.Provider.Resolve.md) | Starts a task that will resolve the conflicting assets in version control. |
| [ResolveIsValid](VersionControl.Provider.ResolveIsValid.md) | Tests if any of the assets in the list have the conflicted state and can be resolved. |
| [Revert](VersionControl.Provider.Revert.md) | Reverts the specified assets by undoing any changes done since the last time you synced. |
| [RevertIsValid](VersionControl.Provider.RevertIsValid.md) | Returns true if Provider.Revert is a valid task to perform on at least one of the given assets in the list. |
| [Status](VersionControl.Provider.Status.md) | Starts a task that will fetch the most recent status about the asset or assets from the revision control system. |
| [Submit](VersionControl.Provider.Submit.md) | Starts a task that submits the assets to version control. |
| [SubmitIsValid](VersionControl.Provider.SubmitIsValid.md) | Returns true if submitting the assets is a valid operation. |
| [UnlockIsValid](VersionControl.Provider.UnlockIsValid.md) | Returns true if unlocking the assets is a valid operation. |
| [UpdateSettings](VersionControl.Provider.UpdateSettings.md) | Starts a task that sends the version control settings to the version control system. |

### Delegates

| Delegate | Description |
| --- | --- |
| [PreCheckoutCallback](VersionControl.Provider.PreCheckoutCallback.md) | Delegate for a user-supplied callback to be called before Version Control Checkout. |
| [PreSubmitCallback](VersionControl.Provider.PreSubmitCallback.md) | Delegate for a user-supplied callback to be called before Version Control Submit. |
