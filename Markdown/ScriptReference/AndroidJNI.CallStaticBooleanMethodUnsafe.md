---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticBooleanMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticBooleanMethodUnsafe.html"
source_sha256: 2401c66c50150ea183a43b33c4c4ef9407a974c52db14bad19b12c18b73f8a3c
---

# [AndroidJNI](AndroidJNI.md).CallStaticBooleanMethodUnsafe

## Declaration

```csharp
public static bool CallStaticBooleanMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
