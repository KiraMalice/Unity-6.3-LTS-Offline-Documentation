---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.ResetToEditorDefaults.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.ResetToEditorDefaults.html"
source_sha256: 5632611a68edc258b53e90ed6ec0660e5de8757a359de2197407605f597f0c71
---

**Method group is Obsolete**

# [Client](PackageManager.Client.md).ResetToEditorDefaults

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
Obsolete 


public static PackageManager.Requests.ResetToEditorDefaultsRequest ResetToEditorDefaults();
```

### Returns

**ResetToEditorDefaultsRequest**
A [ResetToEditorDefaultsRequest](PackageManager.Requests.ResetToEditorDefaultsRequest.md) instance, which you can use to get the success or failure of the ResetToEditorDefaults operation.

### Description

Resets the list of packages installed for this project to the editor's default configuration. This operation clears all packages added to the project and keeps only the packages set for the current editor's default configuration.

`ResetToEditorDefaults()` is an asynchronous operation. Before the operation is complete, you can use the `ResetToEditorDefaultsRequest` instance to monitor the asynchronous operation.  
  
 **Note:** Make sure any other Client operations have completed before calling this method. For more information, see the note on the [Client](PackageManager.Client.md) class reference page.
