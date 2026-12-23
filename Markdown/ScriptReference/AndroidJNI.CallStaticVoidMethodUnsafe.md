---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticVoidMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticVoidMethodUnsafe.html"
source_sha256: 8eeab15975bda89de0857aa640f154c34fa33af24789e49ab9ce9e2ab68f5b28
---

# [AndroidJNI](AndroidJNI.md).CallStaticVoidMethodUnsafe

## Declaration

```csharp
public static void CallStaticVoidMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
