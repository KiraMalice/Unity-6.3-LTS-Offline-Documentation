---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.PreCheckoutCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.PreCheckoutCallback.html"
source_sha256: e83979e5c7790834ad0030af67b9ce536dd08f7dc0bb8800947f9497e26d3a8e
---

# [Provider](VersionControl.Provider.md).PreCheckoutCallback

## Declaration

```csharp
public delegate bool PreCheckoutCallback(VersionControl.AssetList list,
ref string changesetID,
ref string changesetDescription);
```

### Parameters

| Parameter | Description |
| --- | --- |
| list | The list of Assets that will be passed on to the Checkout command. Assets can be removed from or added to this list in the callback. |
| changesetID | Set this to the ID of an existing changeset to check out the listed Assets in that changeset. If no changeset matching the specified ID is found, the checkout will be blocked and an error message raised. Do not set both this and the changesetDescription parameter - this is not supported and an error will be raised. |
| changesetDescription | To check the Assets out in a new changeset, set this description string. This action creates a new changeset, where the Assets open. Do not set both this description string and the changesetID parameter. Setting both causes an error. |

### Description

Delegate for a user-supplied callback to be called before Version Control Checkout.

A PreCheckoutCallback may be set to enable the following:
Permit the check out by returning true from the callback.
Prevent the check out by returning false from the callback.
Modify the list of Assets to be checked out (you may wish to prevent certain Assets being checked out, or ensure that certain Assets are checked out).
Redirect the check out to an existing changeset.
Create a new changeset to check the Assets out in.  
  
Notes:
The AssetList is absolute - Assets and/or their Meta Files will not be automatically added after this callback returns.
Setting both a changesetID and a changesetDescription should ideally allow an existing changeset to be renamed (to change its description) but this is not currently supported.
Attempting to set a changesetDescription when the VCS provider does not support changesets will raise an error. Check for support by calling [Provider.hasChangelistSupport](VersionControl.Provider-hasChangelistSupport.md).
You must not call any code inside this callback that results in a further check out operation being created, as this will lead to potentially infinite recursion.
Be aware of Domain Reloads. If your Assemblies are reloaded at any point then you need to set [Provider.preCheckoutCallback](VersionControl.Provider-preCheckoutCallback.md) again with your chosen callback.  
  
Additional resources: [Provider.preCheckoutCallback](VersionControl.Provider-preCheckoutCallback.md), [Provider.Checkout](VersionControl.Provider.Checkout.md), [AssetDatabase.MakeEditable](AssetDatabase.MakeEditable.md).
