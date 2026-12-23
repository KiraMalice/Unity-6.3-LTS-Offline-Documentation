---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaObject.html"
source_sha256: 90e364469c64467bc84cdc910cf753c364d4762220adb9e366e3b5ebc20797a8
---

# AndroidJavaObject

class in
UnityEngine

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

AndroidJavaObject is the Unity representation of a generic instance of java.lang.Object.

It can be used as type-less interface to an instance of any Java class.
**Note**: this API can be used from custom thread, but requires that thread to be attached to JVM first, see [AndroidJNI.AttachCurrentThread](AndroidJNI.AttachCurrentThread.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [AndroidJavaObject](AndroidJavaObject-ctor.md) | Construct an AndroidJavaObject based on the name of the class. |

### Public Methods

| Method | Description |
| --- | --- |
| [Call](AndroidJavaObject.Call.md) | Calls a Java method on an object (non-static). |
| [CallStatic](AndroidJavaObject.CallStatic.md) | Call a static Java method on a class. |
| [CloneReference](AndroidJavaObject.CloneReference.md) | Creates a clone of the C# object that references the same Java object. |
| [Dispose](AndroidJavaObject.Dispose.md) | IDisposable callback. |
| [Get](AndroidJavaObject.Get.md) | Get the value of a field in an object (non-static). |
| [GetRawClass](AndroidJavaObject.GetRawClass.md) | Retrieves the raw jclass pointer to the Java class.Note: Using raw JNI functions requires advanced knowledge of the Android Java Native Interface (JNI). |
| [GetRawObject](AndroidJavaObject.GetRawObject.md) | Retrieves the raw jobject pointer to the Java object.Note: Using raw JNI functions requires advanced knowledge of the Android Java Native Interface (JNI). |
| [GetStatic](AndroidJavaObject.GetStatic.md) | Get the value of a static field in an object type. |
| [Set](AndroidJavaObject.Set.md) | Set the value of a field in an object (non-static). |
| [SetStatic](AndroidJavaObject.SetStatic.md) | Set the value of a static field in an object type. |
