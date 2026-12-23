---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Scripting.RequiredInterfaceAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Scripting.RequiredInterfaceAttribute.html"
source_sha256: 31e79f0153d10c15af457285cb8c7f531a9216d310cf1768424bb23503cf376e
---

# RequiredInterfaceAttribute

class in
UnityEngine.Scripting

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

When a type is marked, all interface implementations of the specified types will be marked.

```csharp
using System;
using UnityEngine;
using UnityEngine.Scripting;

public class NewBehaviourScript : MonoBehaviour
{
    void Start()
    {
        new Foo();
        new Bar();
        new Jar();
        new GenericFoo<int>();
    }
}

interface IUnused {}

interface IFoo {}

interface IGeneric<T> {}

// Foo will retain IFoo.  IUnused will be removed
[RequiredInterface(typeof(IFoo))]
class Foo : IFoo, IUnused {}

// Bar will retain IGeneric<int> and IGeneric<double>.  IGeneric<string> will be removed
[RequiredInterface(typeof(IGeneric<int>))]
[RequiredInterface(typeof(IGeneric<double>))]
class Bar : IGeneric<int>, IGeneric<string>, IGeneric<double> {}

// Jar will retain IGeneric<int>, IGeneric<string>, and IGeneric<double>
[RequiredInterface(typeof(IGeneric<>))]
class Jar : IGeneric<int>, IGeneric<string>, IGeneric<double> {}

// GenericFoo<T> will retain IGeneric<T>
[RequiredInterface(typeof(IGeneric<>))]
class GenericFoo<T> : IGeneric<T> {}
```
