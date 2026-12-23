---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.PermissionCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.PermissionCallbacks.html"
source_sha256: ad1b204692ac8cacd33f3096ee04c2eb63c2a2eba5b91c0f52029bc68b607a25
---

# PermissionCallbacks

class in
UnityEngine.Android

/

Inherits from:[AndroidJavaProxy](AndroidJavaProxy.md)

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

Contains callbacks invoked when permission request is executed using [Permission.RequestUserPermission](Android.Permission.RequestUserPermission.md).

### Events

| Event | Description |
| --- | --- |
| [PermissionDenied](Android.PermissionCallbacks.PermissionDenied.md) | Triggered when the user chooses Deny for a permission request. |
| [PermissionDeniedAndDontAskAgain](Android.PermissionCallbacks.PermissionDeniedAndDontAskAgain.md) | Triggered when the user chooses Deny And Don't Ask Again for a permission request or denies the permission twice on newer Android versions, or the operating system determines that it should not be requested again. |
| [PermissionGranted](Android.PermissionCallbacks.PermissionGranted.md) | Triggered when the user chooses Allow for a permission request. |
| [PermissionRequestDismissed](Android.PermissionCallbacks.PermissionRequestDismissed.md) | Triggered when the user dismisses the permission request without explicitly choosing any option. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [javaInterface](AndroidJavaProxy-javaInterface.md) | Java interface implemented by the proxy. |

### Public Methods

| Method | Description |
| --- | --- |
| [equals](AndroidJavaProxy-equals.md) | The equivalent of the java.lang.Object equals() method. |
| [hashCode](AndroidJavaProxy-hashCode.md) | The equivalent of the java.lang.Object hashCode() method. |
| [Invoke](AndroidJavaProxy.Invoke.md) | Called by the java vm whenever a method is invoked on the java proxy interface. You can override this to run special code on method invocation, or you can leave the implementation as is, and leave the default behavior which is to look for c# methods matching the signature of the java method. |
| [toString](AndroidJavaProxy-toString.md) | The equivalent of the java.lang.Object toString() method. |
