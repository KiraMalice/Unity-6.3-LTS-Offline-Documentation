---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticFloatMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticFloatMethodUnsafe.html"
source_sha256: c36d36b10b3b58013075cd67ca52e34eff1153bcacf635cba8e1e60ef97d90bc
---

# [AndroidJNI](AndroidJNI.md).CallStaticFloatMethodUnsafe

## Declaration

```csharp
public static float CallStaticFloatMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
