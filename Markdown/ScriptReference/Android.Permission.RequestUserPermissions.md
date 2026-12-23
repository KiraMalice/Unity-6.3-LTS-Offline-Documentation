---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.Permission.RequestUserPermissions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.Permission.RequestUserPermissions.html"
source_sha256: 2cd5230d39d0bfad9fffc205f973efb3fa8acb29549b52c997b26b6423e85e7a
---

# [Permission](Android.Permission.md).RequestUserPermissions

## Declaration

```csharp
public static void RequestUserPermissions(string[] permissions,
Android.PermissionCallbacks callbacks);
```

## Declaration

```csharp
public static void RequestUserPermissions(string[] permissions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callbacks | An instance of callbacks invoked when permission request is executed. |
| permissions | An array of strings that describe the permissions to request. |

### Description

Request the user to grant access to multiple device resources or information that requires authorization.
