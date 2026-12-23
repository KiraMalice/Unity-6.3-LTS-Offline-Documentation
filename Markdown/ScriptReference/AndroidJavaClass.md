---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJavaClass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJavaClass.html"
source_sha256: d6d7b181faebfe649ceb81710696a52d3043a0ccabbf4925ef4d0dc29336dd0a
---

# AndroidJavaClass

class in
UnityEngine

/

Inherits from:[AndroidJavaObject](AndroidJavaObject.md)

/

Implemented in:[UnityEngine.AndroidJNIModule](UnityEngine.AndroidJNIModule.md)

## Declaration

```csharp

```

### Description

AndroidJavaClass is the Unity representation of a generic instance of java.lang.Class.

**Note**: this API can be used from custom thread, but requires that thread to be attached to JVM first, see [AndroidJNI.AttachCurrentThread](AndroidJNI.AttachCurrentThread.md).

### Constructors

| Constructor | Description |
| --- | --- |
| [AndroidJavaClass](AndroidJavaClass-ctor.md) | Construct an AndroidJavaClass from the class name. |

### Inherited Members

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
