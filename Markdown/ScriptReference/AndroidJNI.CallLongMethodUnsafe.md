---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallLongMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallLongMethodUnsafe.html"
source_sha256: edb28314828b41dbac06245e4bfb2e4f7b9f7e2c7343e0718d805b5eed41e3b6
---

# [AndroidJNI](AndroidJNI.md).CallLongMethodUnsafe

## Declaration

```csharp
public static long CallLongMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
