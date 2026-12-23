---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallVoidMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallVoidMethodUnsafe.html"
source_sha256: c0ebe156444e9bbaedfdc09fe44e2e397131772c41675ac12cd17b60c86708a6
---

# [AndroidJNI](AndroidJNI.md).CallVoidMethodUnsafe

## Declaration

```csharp
public static void CallVoidMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
