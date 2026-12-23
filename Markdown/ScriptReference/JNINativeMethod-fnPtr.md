---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JNINativeMethod-fnPtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JNINativeMethod-fnPtr.html"
source_sha256: a64ab56c396af9c7fe356aa9dbbd435ba57c94da6bb35beb0f7769a49d4dedcb
---

# [JNINativeMethod](JNINativeMethod.md).fnPtr

## Declaration

```csharp
public IntPtr fnPtr;
```

### Description

The pointer to the native function that is called from the Java code.

Obtain this pointer by calling `Marshal.GetFunctionPointerForDelegate`, where the delegate refers to a method annotated with `MonoPInvokeCallback` attribute. The method must have the signature: `static ReturnType MyMethod(IntPtr jniEnv, IntPtr objectOrClass, ...);`
