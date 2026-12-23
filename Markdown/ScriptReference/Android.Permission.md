---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.Permission.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.Permission.html"
source_sha256: be33bac97f28517f81563830737b4ed613dff1b10f046c6311b59010d275f7b8
---

# Permission

struct in
UnityEngine.Android

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

Structure describing a permission that requires user authorization.

### Static Properties

| Property | Description |
| --- | --- |
| [Camera](Android.Permission.Camera.md) | Used when requesting permission or checking if permission has been granted to use the camera. |
| [CoarseLocation](Android.Permission.CoarseLocation.md) | Used when requesting permission or checking if permission has been granted to use the users location with coarse granularity. |
| [ExternalStorageRead](Android.Permission.ExternalStorageRead.md) | Used when requesting permission or checking if permission has been granted to read from external storage such as a SD card. |
| [ExternalStorageWrite](Android.Permission.ExternalStorageWrite.md) | Used when requesting permission or checking if permission has been granted to write to external storage such as a SD card. |
| [FineLocation](Android.Permission.FineLocation.md) | Used when requesting permission or checking if permission has been granted to use the users location with high precision. |
| [Microphone](Android.Permission.Microphone.md) | Used when requesting permission or checking if permission has been granted to use the microphone. |

### Static Methods

| Method | Description |
| --- | --- |
| [HasUserAuthorizedPermission](Android.Permission.HasUserAuthorizedPermission.md) | Check if the user has granted access to a device resource or information that requires authorization. |
| [RequestUserPermission](Android.Permission.RequestUserPermission.md) | Request the user to grant access to a device resource or information that requires authorization. |
| [RequestUserPermissions](Android.Permission.RequestUserPermissions.md) | Request the user to grant access to multiple device resources or information that requires authorization. |
| [ShouldShowRequestPermissionRationale](Android.Permission.ShouldShowRequestPermissionRationale.md) | Check whether to display the UI explaining the reason for permission before requesting it. |
