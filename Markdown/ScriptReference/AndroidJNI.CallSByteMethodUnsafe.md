---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallSByteMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallSByteMethodUnsafe.html"
source_sha256: cd7b444323875b400a714148428b6d934bbb4bb56d6356f49570a7eb81fa4f13
---

# [AndroidJNI](AndroidJNI.md).CallSByteMethodUnsafe

## Declaration

```csharp
public static sbyte CallSByteMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
