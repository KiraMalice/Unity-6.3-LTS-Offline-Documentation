---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.PermissionCallbacks.PermissionDeniedAndDontAskAgain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.PermissionCallbacks.PermissionDeniedAndDontAskAgain.html"
source_sha256: b9b47715b759689a04b382a2cba01a24484cb3da5794a7ea954114c5f0ca0231
---

# [PermissionCallbacks](Android.PermissionCallbacks.md).PermissionDeniedAndDontAskAgain

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Permission name. |

### Description

Triggered when the user chooses **Deny And Don't Ask Again** for a permission request or denies the permission twice on newer Android versions, or the operating system determines that it should not be requested again.

If you do not subscribe to this event, Unity triggers [PermissionCallbacks.PermissionDenied](Android.PermissionCallbacks.PermissionDenied.md) as a fallback. On Android versions 12 and newer, it's recommended to use [PermissionCallbacks.PermissionDenied](Android.PermissionCallbacks.PermissionDenied.md) only as `PermissionCallbacks.PermissionDeniedAndDontAskAgain` might show different behavior.  
  
Additional resources: [Permission.ShouldShowRequestPermissionRationale](Android.Permission.ShouldShowRequestPermissionRationale.md)
