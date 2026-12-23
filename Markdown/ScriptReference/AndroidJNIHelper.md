---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.html"
source_sha256: a36ecc94a47717b5330682a2e453f45bb7fcd0a54da02d43031109db156f1980
---

# AndroidJNIHelper

class in
UnityEngine

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

Helper interface for JNI interaction; signature creation and method lookups.  
  
**Note:** Using *raw* JNI functions requires advanced knowledge of the Android Java Native Interface (JNI). *Please take note.*

### Static Properties

| Property | Description |
| --- | --- |
| [debug](AndroidJNIHelper-debug.md) | Set debug to true to log calls through the AndroidJNIHelper. |

### Static Methods

| Method | Description |
| --- | --- |
| [Box](AndroidJNIHelper.Box.md) | Convert primitive to it's object counterpart. |
| [ConvertFromJNIArray](AndroidJNIHelper.ConvertFromJNIArray.md) | Creates a managed array from a Java array. |
| [ConvertToJNIArray](AndroidJNIHelper.ConvertToJNIArray.md) | Creates a Java array from a managed array. |
| [CreateJavaProxy](AndroidJNIHelper.CreateJavaProxy.md) | Creates a java proxy object which connects to the supplied proxy implementation. |
| [CreateJavaRunnable](AndroidJNIHelper.CreateJavaRunnable.md) | Creates a UnityJavaRunnable object (implements java.lang.Runnable). |
| [CreateJNIArgArray](AndroidJNIHelper.CreateJNIArgArray.md) | Creates the parameter array to be used as argument list when invoking Java code through CallMethod() in AndroidJNI. |
| [DeleteJNIArgArray](AndroidJNIHelper.DeleteJNIArgArray.md) | Deletes any local jni references previously allocated by CreateJNIArgArray(). |
| [GetConstructorID](AndroidJNIHelper.GetConstructorID.md) | Scans a particular Java class for a constructor method matching a signature. |
| [GetFieldID](AndroidJNIHelper.GetFieldID.md) | Scans a particular Java class for a field matching a name and a signature. |
| [GetMethodID](AndroidJNIHelper.GetMethodID.md) | Scans a particular Java class for a method matching a name and a signature. |
| [GetSignature](AndroidJNIHelper.GetSignature.md) | Creates the JNI signature string for particular object type. |
| [Unbox](AndroidJNIHelper.Unbox.md) | Converts Java object of a boxed type to its primitive counterpart. |
