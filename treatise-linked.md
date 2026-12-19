# Tapestry from First Principles

> This is the reading copy. Each defined term links to its entry in the [glossary](glossary.md), once in each line, and each line number in brackets links to that line. The page is generated from [treatise.md](treatise.md) by `scripts/build.py`. To change the text, edit treatise.md and run the script.

**Draft under review.** First written on 10 November 2026 and last changed on 19 December 2026. This is not an official Tapestry document, and any line may still change.

## The problem

Tapestry is built to solve one problem. People, and the programs that act for them, need to agree on what their words mean: what a dog is, and which [things](glossary.md#thing) are dogs. No one among them is in charge, so no one can settle it for the rest. And the means have to be few, since everyone has to take up the same ones.

This treatise does not show that they will agree. It describes the means they have: what a [statement](glossary.md#statement) [claims](glossary.md#claim), how statements file a [thing](glossary.md#thing) under a [concept](glossary.md#concept), and how each [observer](glossary.md#observer) comes to a [view](glossary.md#view) of their own. Section 9 calls agreement among those views [loose consensus](glossary.md#loose-consensus), and says that it is a hope and not a result ([9.51](#line-9.51)).

Most of the work is done by one small piece of the [graph](glossary.md#graph), the [class thread](glossary.md#class-thread), which section 5 reaches. Here is one.

```
the dog node  →  all dogs  →  all Irish setters  →  Spot
```

Each arrow is an [edge](glossary.md#edge), and an edge is something an [author](glossary.md#author) has [stated](glossary.md#states). The first states that the [set](glossary.md#set) of all dogs is the [extension](glossary.md#extension) of dog. The second states that the set of all dogs [includes](glossary.md#includes) the set of all Irish setters. The third states that Spot is an [element](glossary.md#element) of the set of all Irish setters. For an [observer](glossary.md#observer) who [accepts](glossary.md#accepts) all three, Spot is a dog ([5.41](#line-5.41)). Sections 1 to 4 define what those [sentences](glossary.md#sentence) use: a [thing](glossary.md#thing), a set, a [concept](glossary.md#concept), a [statement](glossary.md#statement) and the [graph](glossary.md#graph).

The lines come in the order of definition, from a [thing](glossary.md#thing) up to the [graph](glossary.md#graph). The reasons run the other way, from the problem down to the axioms. Section 10 says which part of the problem each of Tapestry's own axioms serves.

## How to read this

This treatise rebuilds the core of Tapestry from the ground up: [things](glossary.md#thing), [sets](glossary.md#set), [concepts](glossary.md#concept), the [graph](glossary.md#graph) that [stands for](glossary.md#stands-for) them, and the [observers](glossary.md#observer) who judge it. Nothing in it depends on a wire format: there are no event numbers, tags or relays.

Each section opens with a whole-number line, its thesis: one [sentence](glossary.md#sentence) that says what the section establishes. Read alone, the whole-number lines give the whole in nineteen sentences. A thesis carries no label, and no line rests on one.

Every other numbered line carries one of seven labels.

| Label | What it is | What it asks of the reader |
| --- | --- | --- |
| Primitive | A term taken as understood. It is explained, never defined. | To take the term as given |
| Definition | Introduces a term, using terms already introduced and ordinary words. | Nothing: it only fixes usage |
| Axiom | A commitment the system makes without proof. It could have been otherwise. | To grant it, or reject the system |
| [Requirement](glossary.md#requirement) | Something demanded of a [tapestry](glossary.md#tapestry), which a tapestry may [fulfil](glossary.md#fulfils) or not. One that fulfils them all is [well-formed](glossary.md#well-formed) ([8.0](#line-8.0)). | To test a tapestry against it |
| Theorem | [Entailed](glossary.md#entails) by the lines cited in brackets after the label. | To check the step |
| Observation | That something is possible, or that one [sentence](glossary.md#sentence) does not [entail](glossary.md#entails) another. Its ground is the case given beneath it. | To check the case |
| Convention | A choice of [name](glossary.md#name) or direction. Nothing rests on it but consistency. | To remember it |

The numbering is hierarchical. Line 3.2 belongs under 3, and 3.21 under 3.2. The label tells how a line stands. The numbers in brackets tell what it stands on.

A definition may use ordinary words, and the lines depend on a few of them. Those few are named here once and are not defined. From arithmetic the treatise takes counting and order. Counting gives "exactly one", "at most one", "twice", "more" and "fewer", and a count that comes to an end. Order gives "first", "next" and "last", and a scale with two ends. From plain logic it takes "every", "some", "no", "and", "or" and "if", and a question with its answer. From language it takes the word and the letter. A word is written as letters in order, and words written with the same letters in the same order are one word.

Three principles of language apply throughout.

1. One term, one meaning. A term introduced in **bold** is used in that sense only.
2. One [relation](glossary.md#relation), one verb. The table in the last section gives each verb and the two [sorts](glossary.md#sort) of [thing](glossary.md#thing) it [joins](glossary.md#joins).
3. A [sentence](glossary.md#sentence) that uses a verb between the wrong [sorts](glossary.md#sort) of [thing](glossary.md#thing) is not [false](glossary.md#false). It is [meaningless](glossary.md#meaningless) ([1.33](#line-1.33)). "A [concept](glossary.md#concept) has an [element](glossary.md#element)" and "a [set](glossary.md#set) [subsumes](glossary.md#subsumes) a set" are two such sentences ([2.6](#line-2.6), [3.3](#line-3.3)).

The running example is Spot, the Irish setter, the dog and the dog breed. Examples are in italics. An example illustrates a line and is never a premise for one. The case beneath an Observation is the one exception: it is that line's ground.

This is a reconstruction, written from the team's documents named at the end. Where those documents are silent, or use one word in two senses, a choice was made here. Section 10 gives every such choice.

## 1. Things

<a id="line-1"></a>**1** Everything later is built from four undefined notions: a [thing](glossary.md#thing), a [relation](glossary.md#relation), a [sentence](glossary.md#sentence), and one thing [standing for](glossary.md#stands-for) another.

The logical terms used throughout are defined here, once.

<a id="line-1.0"></a>**1.0** *Primitive.* A **[thing](glossary.md#thing)** is whatever can be told apart from everything else.

<a id="line-1.01"></a>**1.01** *Definition.* A question is **[definite](glossary.md#definite)** when it has exactly one of two answers, yes or no.

<a id="line-1.1"></a>**1.1** *Primitive.* A **[relation](glossary.md#relation)** is a way one [thing](glossary.md#thing) can stand to a thing, which may be the same thing or another. When one thing stands that way to a second, the relation holds from the first to the second.

<a id="line-1.11"></a>**1.11** *Axiom.* For any [relation](glossary.md#relation) and any two [things](glossary.md#thing) taken in order, whether the relation holds from the first to the second is [definite](glossary.md#definite). Order matters: whether it holds from a to b is one question, and whether it holds from b to a is another.

<a id="line-1.12"></a>**1.12** *Definition.* **[Identity](glossary.md#identity)** is the [relation](glossary.md#relation) that holds from each [thing](glossary.md#thing) to itself and to nothing else.

<a id="line-1.13"></a>**1.13** *Theorem ([1.11](#line-1.11), [1.12](#line-1.12)).* [Identity](glossary.md#identity) is [definite](glossary.md#definite). For any a and b, either a is the same [thing](glossary.md#thing) as b or it is not.

<a id="line-1.2"></a>**1.2** *Primitive.* A **[sentence](glossary.md#sentence)** is a string of words that puts something forward as so. The sentence **[claims](glossary.md#claim)** what it puts forward, and what it claims is its **[claim](glossary.md#claim)**. A sentence is **[true](glossary.md#true)** when [things](glossary.md#thing) are as it claims, and **[false](glossary.md#false)** when they are not.

<a id="line-1.21"></a>**1.21** *Definition.* One [sentence](glossary.md#sentence) **[entails](glossary.md#entails)** another when the second cannot be [false](glossary.md#false) while the first is [true](glossary.md#true). Several sentences entail another when it cannot be false while all of them are true. A line that "follows from" other lines is entailed by them.

<a id="line-1.22"></a>**1.22** *Definition.* A [relation](glossary.md#relation) **[chains](glossary.md#chains)** when, for any a, b and c, its holding from a to b and from b to c [entails](glossary.md#entails) its holding from a to c.

<a id="line-1.23"></a>**1.23** *Definition.* A [relation](glossary.md#relation) **[passes through](glossary.md#passes-through)** a second relation when, for any a, b and c, the first holding from a to b and the second holding from b to c [entails](glossary.md#entails) the first holding from a to c.

<a id="line-1.24"></a>**1.24** *Definition.* A **[sequence](glossary.md#sequence)** under a [relation](glossary.md#relation) is a number of [things](glossary.md#thing) taken in order, in which the relation holds from each to the next. A **[loop](glossary.md#loop)** is a sequence whose last thing is also its first.

<a id="line-1.3"></a>**1.3** *Axiom.* Whatever this treatise introduces is a [thing](glossary.md#thing): a [set](glossary.md#set), a [concept](glossary.md#concept), a [sentence](glossary.md#sentence), a [node](glossary.md#node), a [relation](glossary.md#relation), and the rest. Each can therefore stand in relations of its own.

*Example. Spot is a [thing](glossary.md#thing). The [set](glossary.md#set) of all dogs is a thing. The [concept](glossary.md#concept) of a dog is a thing. These are three things, not one.*

<a id="line-1.31"></a>**1.31** *Definition.* A **[sort](glossary.md#sort)** is a heading under which this treatise classes [things](glossary.md#thing): thing, [set](glossary.md#set), [concept](glossary.md#concept), [condition](glossary.md#condition), [sentence](glossary.md#sentence), [statement](glossary.md#statement), [author](glossary.md#author), [observer](glossary.md#observer), [node](glossary.md#node), [concept node](glossary.md#concept-node), [set node](glossary.md#set-node), [property](glossary.md#property), [property node](glossary.md#property-node), [schema](glossary.md#schema), [schema node](glossary.md#schema-node), [tapestry](glossary.md#tapestry), [requirement](glossary.md#requirement), [lexicon entry](glossary.md#lexicon-entry), [lexicon](glossary.md#lexicon), [part of speech](glossary.md#part-of-speech), [relation node](glossary.md#relation-node), [frame](glossary.md#frame), [moment](glossary.md#moment), [timeline](glossary.md#timeline), [period](glossary.md#period), [condition node](glossary.md#condition-node), [context](glossary.md#context), [calendar](glossary.md#calendar). Sorts overlap. A concept node is also a node, and everything is also a thing. The word "kind" is kept for 3.3.

<a id="line-1.32"></a>**1.32** *Definition.* A [relation](glossary.md#relation) **[joins](glossary.md#joins)** two [sorts](glossary.md#sort) of [thing](glossary.md#thing) when it can hold only from a thing of the first sort to a thing of the second.

<a id="line-1.33"></a>**1.33** *Definition.* A [sentence](glossary.md#sentence) is **[meaningless](glossary.md#meaningless)** when it uses the verb of a [relation](glossary.md#relation) between [sorts](glossary.md#sort) of [thing](glossary.md#thing) that the relation does not [join](glossary.md#joins). A meaningless sentence is neither [true](glossary.md#true) nor [false](glossary.md#false).

<a id="line-1.4"></a>**1.4** *Primitive.* One [thing](glossary.md#thing) may **[stand for](glossary.md#stands-for)** another, as a [name](glossary.md#name) stands for what it names and a portrait for its sitter.

<a id="line-1.41"></a>**1.41** *Axiom.* Nothing [stands for](glossary.md#stands-for) itself. What stands for a [thing](glossary.md#thing) is a different thing.

*Example. The [name](glossary.md#name) "Spot" has four letters. Spot has four legs.*

<a id="line-1.42"></a>**1.42** *Definition.* A **[name](glossary.md#name)** is a word, or a string of words, that [stands for](glossary.md#stands-for) a [thing](glossary.md#thing) ([1.4](#line-1.4)). A thing with a name is named.

## 2. Sets

<a id="line-2"></a>**2** A [set](glossary.md#set) is its [elements](glossary.md#element) and nothing more, and only a set can have an element or a [subset](glossary.md#subset).

<a id="line-2.0"></a>**2.0** *Primitive.* A **[set](glossary.md#set)** is a collection of [things](glossary.md#thing), taken as one thing. The things collected are its **[elements](glossary.md#element)**. **[Membership](glossary.md#membership)** is the [relation](glossary.md#relation) that holds from a thing to a set when the thing is an element of the set.

<a id="line-2.1"></a>**2.1** *Axiom.* A [set](glossary.md#set) is its [elements](glossary.md#element) and nothing more. Sets with the same elements are the same set.

<a id="line-2.11"></a>**2.11** *Theorem ([2.1](#line-2.1)).* No [name](glossary.md#name), order or maker is part of a [set](glossary.md#set). Two descriptions that collect the same [things](glossary.md#thing) describe one set. A set cannot change: a collection with one [element](glossary.md#element) more is a different set.

<a id="line-2.2"></a>**2.2** *Theorem ([1.11](#line-1.11), [2.0](#line-2.0)).* [Membership](glossary.md#membership) is [definite](glossary.md#definite). For any [thing](glossary.md#thing) a and any [set](glossary.md#set) S, a is an [element](glossary.md#element) of S or it is not.

<a id="line-2.3"></a>**2.3** *Axiom.* [Membership](glossary.md#membership) has no [loops](glossary.md#loop) ([1.24](#line-1.24)).

<a id="line-2.31"></a>**2.31** *Theorem ([2.3](#line-2.3)).* No [set](glossary.md#set) is an [element](glossary.md#element) of itself. There is no set of everything, since it would be one of its own elements.

<a id="line-2.32"></a>**2.32** *Axiom.* Short of a [loop](glossary.md#loop), [sets](glossary.md#set) exist freely. For any [things](glossary.md#thing), there is the set of exactly those things. For any set and any [definite](glossary.md#definite) question about its [elements](glossary.md#element), there is the set of those elements for which the answer is yes.

<a id="line-2.4"></a>**2.4** *Definition.* S is a **[subset](glossary.md#subset)** of T when every [element](glossary.md#element) of S is an element of T. The same [relation](glossary.md#relation) named from T's side: T **[includes](glossary.md#includes)** S.

<a id="line-2.41"></a>**2.41** *Theorem ([2.4](#line-2.4)).* Every [set](glossary.md#set) is a [subset](glossary.md#subset) of itself.

<a id="line-2.42"></a>**2.42** *Theorem ([2.4](#line-2.4), [1.22](#line-1.22)).* [Subset](glossary.md#subset) [chains](glossary.md#chains). If S is a subset of T and T is a subset of U, then S is a subset of U.

<a id="line-2.43"></a>**2.43** *Theorem ([2.4](#line-2.4), [1.23](#line-1.23)).* [Membership](glossary.md#membership) [passes through](glossary.md#passes-through) [subset](glossary.md#subset). If a is an [element](glossary.md#element) of S and S is a subset of T, then a is an element of T.

<a id="line-2.5"></a>**2.5** *Observation.* [Membership](glossary.md#membership) does not [chain](glossary.md#chains). "a is an [element](glossary.md#element) of S" and "S is an element of T" do not [entail](glossary.md#entails) that a is an element of T.

*Case. Let S be the [set](glossary.md#set) whose only [element](glossary.md#element) is Spot, and T the set whose only element is S ([2.32](#line-2.32)). Spot is an element of S, and S is an element of T. The only element of T is S. Spot is not S, since otherwise S would be an element of itself, against 2.31. So Spot is not an element of T.*

<a id="line-2.6"></a>**2.6** *Theorem ([2.0](#line-2.0), [2.4](#line-2.4), [1.32](#line-1.32), [1.33](#line-1.33)).* [Membership](glossary.md#membership) [joins](glossary.md#joins) a [thing](glossary.md#thing) to a [set](glossary.md#set). [Subset](glossary.md#subset) joins a set to a set. Said of anything that is not a set, "it has an [element](glossary.md#element)" and "it has a subset" are [meaningless](glossary.md#meaningless).

<a id="line-2.7"></a>**2.7** *Definition.* The **[empty set](glossary.md#empty-set)** is the [set](glossary.md#set) with no [elements](glossary.md#element).

<a id="line-2.71"></a>**2.71** *Theorem ([2.1](#line-2.1), [2.7](#line-2.7)).* There is only one [empty set](glossary.md#empty-set).

## 3. Concepts

<a id="line-3"></a>**3** A [concept](glossary.md#concept) is a [rule](glossary.md#rule). Its [intension](glossary.md#intension) is the [set](glossary.md#set) of [conditions](glossary.md#condition) it asks for, its [extension](glossary.md#extension) is the set of [things](glossary.md#thing) that [meet](glossary.md#meets) them, and the concept is neither of the two sets.

<a id="line-3.0"></a>**3.0** *Primitive.* A **[concept](glossary.md#concept)** is a **[rule](glossary.md#rule)** of admission: something a [thing](glossary.md#thing) either **[satisfies](glossary.md#satisfies)** or does not. "Concept" and "rule" are two [names](glossary.md#name) for one [sort](glossary.md#sort) of thing. A rule **[admits](glossary.md#admits)** what satisfies it.

<a id="line-3.001"></a>**3.001** *Primitive.* A **[judgement](glossary.md#judgement)** is a decision that something is so. Whoever makes it is an **[observer](glossary.md#observer)**.

<a id="line-3.002"></a>**3.002** *Primitive.* A **[procedure](glossary.md#procedure)** is a series of steps fixed beforehand. Whoever follows the steps on the same [thing](glossary.md#thing) reaches the same result, and no step asks for a [judgement](glossary.md#judgement). A result is **[computed](glossary.md#computed)** when a procedure yields it.

*Example. Long division is a [procedure](glossary.md#procedure). Two people who divide 91 by 7 both reach 13.*

<a id="line-3.01"></a>**3.01** *Axiom.* Whether a [thing](glossary.md#thing) [satisfies](glossary.md#satisfies) a [concept](glossary.md#concept) is a [judgement](glossary.md#judgement). For one [observer](glossary.md#observer) the question is [definite](glossary.md#definite), and that is the sense in which 1.11 holds of it: two observers may answer differently. Sections 3 to 8 keep one observer fixed. Section 9 lets the observer vary.

<a id="line-3.02"></a>**3.02** *Primitive.* A **[condition](glossary.md#condition)** is something asked of a [thing](glossary.md#thing). A thing **[meets](glossary.md#meets)** a condition or does not.

*Example. To have four legs is a [condition](glossary.md#condition). Spot [meets](glossary.md#meets) it.*

<a id="line-3.1"></a>**3.1** *Definition.* The **[intension](glossary.md#intension)** of a [concept](glossary.md#concept) is the [set](glossary.md#set) of its [conditions](glossary.md#condition) ([3.02](#line-3.02)): what a [thing](glossary.md#thing) must [meet](glossary.md#meets) to be [admitted](glossary.md#admits). To [satisfy](glossary.md#satisfies) a concept is to meet every condition in its intension.

<a id="line-3.11"></a>**3.11** *Axiom.* A [concept](glossary.md#concept) is told apart from other concepts by what it takes to [satisfy](glossary.md#satisfies) it, and never by which [things](glossary.md#thing) happen to satisfy it.

<a id="line-3.12"></a>**3.12** *Axiom.* A [concept](glossary.md#concept) is not a [set](glossary.md#set). A [rule](glossary.md#rule) collects nothing. It [admits](glossary.md#admits) or it does not.

<a id="line-3.2"></a>**3.2** *Definition.* The **[extension](glossary.md#extension)** of a [concept](glossary.md#concept) over a [set](glossary.md#set) S is the set of those [elements](glossary.md#element) of S that [satisfy](glossary.md#satisfies) it.

<a id="line-3.21"></a>**3.21** *Theorem ([3.01](#line-3.01), [2.32](#line-2.32), [2.1](#line-2.1)).* Over any one [set](glossary.md#set), a [concept](glossary.md#concept) has exactly one [extension](glossary.md#extension).

<a id="line-3.22"></a>**3.22** *Observation.* An [extension](glossary.md#extension) may be empty.

*Case. Nothing [satisfies](glossary.md#satisfies) "unicorn". It is a [rule](glossary.md#rule) all the same, and its [extension](glossary.md#extension) is the [empty set](glossary.md#empty-set) ([2.7](#line-2.7)).*

<a id="line-3.23"></a>**3.23** *Observation.* Two [concepts](glossary.md#concept) may have the same [extension](glossary.md#extension).

*Case. "Animal with a heart" and "animal with kidneys" are different [rules](glossary.md#rule). The same animals [satisfy](glossary.md#satisfies) both.*

<a id="line-3.24"></a>**3.24** *Theorem ([3.11](#line-3.11), [3.23](#line-3.23), [2.1](#line-2.1)).* A [concept](glossary.md#concept) is not its [extension](glossary.md#extension). If it were, the two concepts of 3.23 would be one concept ([2.1](#line-2.1)), against 3.11. Axiom 3.12 says more: a concept is no [set](glossary.md#set) at all.

<a id="line-3.25"></a>**3.25** *Definition.* A [concept](glossary.md#concept) **[has as its extension](glossary.md#has-as-its-extension)** the [set](glossary.md#set) of 3.2. This and having an [intension](glossary.md#intension) ([3.1](#line-3.1)) are the two [relations](glossary.md#relation) in this treatise that [join](glossary.md#joins) a concept to a set.

<a id="line-3.26"></a>**3.26** *Theorem ([2.6](#line-2.6), [3.12](#line-3.12)).* A [concept](glossary.md#concept) has no [elements](glossary.md#element) and no [subsets](glossary.md#subset). Only its two [sets](glossary.md#set) can have them: the elements of its [intension](glossary.md#intension) are [conditions](glossary.md#condition), and the elements of its [extension](glossary.md#extension) are the [things](glossary.md#thing) that [satisfy](glossary.md#satisfies) it.

<a id="line-3.27"></a>**3.27** *Definition.* A [thing](glossary.md#thing) is an **[instance](glossary.md#instance)** of a [concept](glossary.md#concept) when it is an [element](glossary.md#element) of the concept's [extension](glossary.md#extension). By 3.2 this is the [relation](glossary.md#relation) of [satisfying](glossary.md#satisfies), named from the side of the extension.

<a id="line-3.3"></a>**3.3** *Definition.* [Concept](glossary.md#concept) C **[subsumes](glossary.md#subsumes)** concept D when the [intension](glossary.md#intension) of C is a [subset](glossary.md#subset) of the intension of D: every [condition](glossary.md#condition) of C is also a condition of D. D is then **[a kind of](glossary.md#a-kind-of)** C.

*Example. Irish setter keeps every [condition](glossary.md#condition) of dog and adds more. So dog [subsumes](glossary.md#subsumes) Irish setter, and Irish setter is [a kind of](glossary.md#a-kind-of) dog.*

<a id="line-3.31"></a>**3.31** *Theorem ([3.3](#line-3.3), [3.1](#line-3.1), [3.2](#line-3.2), [2.4](#line-2.4)).* If C [subsumes](glossary.md#subsumes) D, then over any [set](glossary.md#set) the [extension](glossary.md#extension) of D is a [subset](glossary.md#subset) of the extension of C. Whatever [meets](glossary.md#meets) every [condition](glossary.md#condition) of D meets every condition of C. The two subsets point in opposite directions: more conditions, fewer [instances](glossary.md#instance).

<a id="line-3.32"></a>**3.32** *Observation.* The converse fails. That the [extension](glossary.md#extension) of D is a [subset](glossary.md#subset) of the extension of C does not [entail](glossary.md#entails) that C [subsumes](glossary.md#subsumes) D.

*Case. Take the two [concepts](glossary.md#concept) of 3.23. Over the animals their [extensions](glossary.md#extension) are one [set](glossary.md#set), so each is a [subset](glossary.md#subset) of the other ([2.41](#line-2.41)). Neither [intension](glossary.md#intension) is a subset of the other, so neither concept [subsumes](glossary.md#subsumes) the other.*

<a id="line-3.33"></a>**3.33** *Theorem ([3.3](#line-3.3), [2.41](#line-2.41), [2.42](#line-2.42)).* [Subsumption](glossary.md#subsumes) [chains](glossary.md#chains), and every [concept](glossary.md#concept) subsumes itself, because [subset](glossary.md#subset) does.

<a id="line-3.34"></a>**3.34** *Theorem ([3.26](#line-3.26), [3.31](#line-3.31), [3.32](#line-3.32), [1.33](#line-1.33)).* "D is a [subset](glossary.md#subset) of C", said of two [concepts](glossary.md#concept), is [meaningless](glossary.md#meaningless). Two different [sentences](glossary.md#sentence) can be meant. One is about [intensions](glossary.md#intension): C [subsumes](glossary.md#subsumes) D, where it is the intension of C that is the subset. The other is about [extensions](glossary.md#extension): the extension of D is a subset of the extension of C. The first [entails](glossary.md#entails) the second. The second does not entail the first.

<a id="line-3.5"></a>**3.5** *Theorem ([1.3](#line-1.3), [2.0](#line-2.0), [3.27](#line-3.27)).* A [concept](glossary.md#concept) is a [thing](glossary.md#thing), so a concept can be an [element](glossary.md#element) of a [set](glossary.md#set), and an [instance](glossary.md#instance) of another concept.

*Example. Take dog breed as a [concept](glossary.md#concept) that [admits](glossary.md#admits) concepts. The concept Irish setter [satisfies](glossary.md#satisfies) it, and so is an [instance](glossary.md#instance) of dog breed.*

<a id="line-3.51"></a>**3.51** *Observation.* "x is an [instance](glossary.md#instance) of C" and "C [subsumes](glossary.md#subsumes) x" are different [relations](glossary.md#relation), and neither [entails](glossary.md#entails) the other.

*Case. The [concept](glossary.md#concept) Irish setter is an [instance](glossary.md#instance) of dog breed. It is not [a kind of](glossary.md#a-kind-of) dog breed: Spot [satisfies](glossary.md#satisfies) Irish setter, and Spot does not satisfy dog breed. The concept Irish setter is a kind of dog. It is not an instance of dog: a concept does not bark.*

<a id="line-3.52"></a>**3.52** *Observation.* [Instance](glossary.md#instance) does not [chain](glossary.md#chains). This resembles 2.5, but the middle term here is a [concept](glossary.md#concept) and not its [extension](glossary.md#extension).

*Case. Spot is an [instance](glossary.md#instance) of Irish setter. Irish setter is an instance of dog breed. Spot is not an instance of dog breed.*

<a id="line-3.53"></a>**3.53** *Theorem ([3.31](#line-3.31), [2.43](#line-2.43), [3.27](#line-3.27), [1.23](#line-1.23)).* [Instance](glossary.md#instance) [passes through](glossary.md#passes-through) "is [a kind of](glossary.md#a-kind-of)". If x is an instance of D and D is a kind of C, then x is an instance of C.

*Example. Spot is an [instance](glossary.md#instance) of Irish setter, and Irish setter is [a kind of](glossary.md#a-kind-of) dog. So Spot is an instance of dog.*

## 4. Statements and the graph

<a id="line-4"></a>**4** A [tapestry](glossary.md#tapestry) is the [graph](glossary.md#graph) drawn from one [record](glossary.md#record): its [nodes](glossary.md#node) are what is kept there under an [address](glossary.md#address), and its [edges](glossary.md#edge) are what the [statements](glossary.md#statement) in those nodes [claim](glossary.md#claim).

It takes a [statement](glossary.md#statement), a [record](glossary.md#record), a [node](glossary.md#node), an [edge](glossary.md#edge) and a [graph](glossary.md#graph) to say this exactly, at 4.32.

<a id="line-4.0"></a>**4.0** *Primitive.* A **[statement](glossary.md#statement)** is a [sentence](glossary.md#sentence) that someone has made, by saying it or by writing it down. Whoever made it is its **[author](glossary.md#author)**. To **[state](glossary.md#states)** something is to make a statement that [claims](glossary.md#claim) it.

<a id="line-4.01"></a>**4.01** *Axiom.* Every [statement](glossary.md#statement) has exactly one [author](glossary.md#author).

<a id="line-4.02"></a>**4.02** *Axiom.* That a [statement](glossary.md#statement) was made does not [entail](glossary.md#entails) that it is [true](glossary.md#true). It entails that its [author](glossary.md#author) made it, and nothing about what it [claims](glossary.md#claim).

<a id="line-4.03"></a>**4.03** *Axiom.* Each [statement](glossary.md#statement) this treatise deals with [claims](glossary.md#claim) one of two [things](glossary.md#thing), either [outright](glossary.md#outright) or in exactly one [context](glossary.md#context) ([19.0](#line-19.0)): that a [relation](glossary.md#relation) holds from one thing to a thing, or that it does not.

<a id="line-4.04"></a>**4.04** *Definition.* An [observer](glossary.md#observer) **[accepts](glossary.md#accepts)** a [statement](glossary.md#statement) by judging that it is [true](glossary.md#true).

<a id="line-4.05"></a>**4.05** *Definition.* [Statements](glossary.md#statement) **[place](glossary.md#places)** a [thing](glossary.md#thing) in a [set](glossary.md#set) when their [claims](glossary.md#claim), taken together, [entail](glossary.md#entails) that the thing is an [element](glossary.md#element) of that set.

<a id="line-4.06"></a>**4.06** *Primitive.* A **[record](glossary.md#record)** is a lasting store: what is put in one stays there and can be found again. A [thing](glossary.md#thing) kept in one is **[on record](glossary.md#on-record)**.

<a id="line-4.1"></a>**4.1** *Definition.* A **[node](glossary.md#node)** is a [thing](glossary.md#thing) [on record](glossary.md#on-record) that has an **[address](glossary.md#address)**: a [name](glossary.md#name) ([1.42](#line-1.42)) by which the [record](glossary.md#record) finds it.

<a id="line-4.11"></a>**4.11** *Axiom.* Every [node](glossary.md#node) has exactly one [author](glossary.md#author), who made it. The **[content](glossary.md#content)** of a node is what is kept in it: [statements](glossary.md#statement) by its author.

<a id="line-4.12"></a>**4.12** *Convention.* "Tapestry", with a capital, [names](glossary.md#name) the team's system and its documents. "A [tapestry](glossary.md#tapestry)", without one, is the [thing](glossary.md#thing) defined at 4.32.

<a id="line-4.13"></a>**4.13** *Definition.* A **[concept node](glossary.md#concept-node)** is a [node](glossary.md#node) that [stands for](glossary.md#stands-for) a [concept](glossary.md#concept). A **[set node](glossary.md#set-node)** is a node that stands for a [set](glossary.md#set). For short, **[the concept of](glossary.md#the-concept-of-a-concept-node)** a concept node is the concept it stands for, and **[the set of](glossary.md#the-set-of-a-set-node)** a set node is the set it stands for.

<a id="line-4.14"></a>**4.14** *Theorem ([1.41](#line-1.41), [4.13](#line-4.13)).* A [concept node](glossary.md#concept-node) is not a [concept](glossary.md#concept), and a [set node](glossary.md#set-node) is not a [set](glossary.md#set).

<a id="line-4.2"></a>**4.2** *Definition.* An **[edge](glossary.md#edge)** is a [claim](glossary.md#claim) that a named [relation](glossary.md#relation) ([1.42](#line-1.42)) holds from one [node](glossary.md#node) to a node, which may be the same node or another ([1.1](#line-1.1)). The first node is its **[source](glossary.md#source)** and the second its **[target](glossary.md#target)**. The [name](glossary.md#name) of the relation is its **[type](glossary.md#type)**. An edge **[runs from](glossary.md#runs-from)** its source to its target.

<a id="line-4.21"></a>**4.21** *Definition.* An [edge](glossary.md#edge) is **[stated](glossary.md#stated-of-an-edge)** when some [statement](glossary.md#statement) [claims](glossary.md#claim) it. An [observer](glossary.md#observer) [accepts](glossary.md#accepts) an edge when statements the observer accepts [entail](glossary.md#entails) it.

<a id="line-4.22"></a>**4.22** *Definition.* An [edge](glossary.md#edge) is **[explicit](glossary.md#explicit)** when the [content](glossary.md#content) of some [node](glossary.md#node) is a [statement](glossary.md#statement) of that edge and nothing else. That node is given over to the edge. Otherwise the edge is **[implicit](glossary.md#implicit)**: statements in the content of nodes [entail](glossary.md#entails) it, and no node is given over to it.

<a id="line-4.23"></a>**4.23** *Axiom.* [Edges](glossary.md#edge) are [implicit](glossary.md#implicit) unless an [author](glossary.md#author) chooses otherwise. An author makes an edge [explicit](glossary.md#explicit) when the edge itself is meant to be judged by others. An edge of any [type](glossary.md#type) may be made explicit, but not every edge of a [tapestry](glossary.md#tapestry) can be ([8.34](#line-8.34)). Tapestry's documents [name](glossary.md#name) four types that are usually explicit. This treatise treats three: an [enumeration](glossary.md#enumeration) ([7.3](#line-7.3)), an [import](glossary.md#import) ([9.41](#line-9.41)) and a [supersession](glossary.md#supersession) ([9.43](#line-9.43)). The fourth says that one [node](glossary.md#node) was made from another.

<a id="line-4.3"></a>**4.3** *Definition.* A **[graph](glossary.md#graph)** is a [set](glossary.md#set) of [nodes](glossary.md#node) together with a set of [edges](glossary.md#edge) that [run from](glossary.md#runs-from) nodes of that set to nodes of that set.

<a id="line-4.31"></a>**4.31** *Definition.* A **[path](glossary.md#path)** is a [sequence](glossary.md#sequence) of [edges](glossary.md#edge) in which the [target](glossary.md#target) of each is the [source](glossary.md#source) of the next. A path [runs from](glossary.md#runs-from) the source of its first edge to the target of its last. An edge **[lies on](glossary.md#lies-on)** a path when it is in the sequence. A [node](glossary.md#node) lies on a path when it is the source or the target of such an edge.

<a id="line-4.32"></a>**4.32** *Definition.* A **[tapestry](glossary.md#tapestry)** is the [graph](glossary.md#graph) ([4.3](#line-4.3)) drawn from one [record](glossary.md#record) ([4.06](#line-4.06)). Its [nodes](glossary.md#node) are all the nodes on that record ([4.1](#line-4.1)). Its [edges](glossary.md#edge) are all the edges that the [statements](glossary.md#statement) made [outright](glossary.md#outright) ([19.1](#line-19.1)) in the [content](glossary.md#content) of those nodes [claim](glossary.md#claim) or [entail](glossary.md#entails) ([4.2](#line-4.2), [4.22](#line-4.22)). The statements **[of](glossary.md#of-a-tapestry)** a tapestry are the statements in the content of its nodes ([4.11](#line-4.11)).

<a id="line-4.33"></a>**4.33** *Axiom.* A [record](glossary.md#record) keeps only as many [nodes](glossary.md#node) as can be counted to an end. A [tapestry](glossary.md#tapestry) is therefore **[finite](glossary.md#finite)**: its nodes and its [edges](glossary.md#edge) can each be counted to an end.

<a id="line-4.4"></a>**4.4** *Axiom.* A [tapestry](glossary.md#tapestry) is closed on its [nodes](glossary.md#node). The [sets](glossary.md#set) that its [set nodes](glossary.md#set-node) [stand for](glossary.md#stands-for) are sets of its nodes, and the [concepts](glossary.md#concept) that its [concept nodes](glossary.md#concept-node) stand for may [admit](glossary.md#admits) [things](glossary.md#thing) off the [record](glossary.md#record) too. The set over which [extensions](glossary.md#extension) are taken ([3.2](#line-3.2)) is the set of its nodes.

<a id="line-4.41"></a>**4.41** *Convention.* A [node](glossary.md#node) may also [stand for](glossary.md#stands-for) something outside the [record](glossary.md#record), as the node Spot stands for a dog. That [relation](glossary.md#relation) lies outside this treatise. From here on, "Spot" [names](glossary.md#name) the node.

<a id="line-4.5"></a>**4.5** *Axiom.* [Membership](glossary.md#membership) is [stated](glossary.md#states), not [computed](glossary.md#computed). In a [tapestry](glossary.md#tapestry) a [node](glossary.md#node) is an [instance](glossary.md#instance) of a [concept](glossary.md#concept) exactly when [statements](glossary.md#statement) that the [observer](glossary.md#observer) [accepts](glossary.md#accepts) [place](glossary.md#places) it in the concept's [extension](glossary.md#extension). No [procedure](glossary.md#procedure) works it out from the node's [content](glossary.md#content). This is how the [judgement](glossary.md#judgement) of 3.01 is made.

<a id="line-4.52"></a>**4.52** *Theorem ([2.11](#line-2.11), [4.13](#line-4.13), [4.5](#line-4.5)).* Which [set](glossary.md#set) a [set node](glossary.md#set-node) [stands for](glossary.md#stands-for) depends on which [statements](glossary.md#statement) are [accepted](glossary.md#accepts). Under another [observer](glossary.md#observer), or once further statements are made, the same [node](glossary.md#node) stands for a different set. A set cannot change ([2.11](#line-2.11)). This is why node and set are kept apart. Like [satisfying](glossary.md#satisfies) ([3.01](#line-3.01)), what a set node stands for is [definite](glossary.md#definite) for one observer and may differ between two.

<a id="line-4.6"></a>**4.6** *Definition.* A [node](glossary.md#node) may keep in its [content](glossary.md#content) [edges](glossary.md#edge) that [statements](glossary.md#statement) in other nodes already [entail](glossary.md#entails). A [set node](glossary.md#set-node) may keep its [elements](glossary.md#element) in this way, and a [property node](glossary.md#property-node) ([7.01](#line-7.01)) its [allowed values](glossary.md#allowed-value). What is kept in this way is a **[copy](glossary.md#copy)** of those edges.

<a id="line-4.61"></a>**4.61** *Axiom.* A [copy](glossary.md#copy) decides nothing. Where a copy and the [edges](glossary.md#edge) it copies disagree, the edges are right and the copy is remade.

## 5. Class threads

<a id="line-5"></a>**5** A [class thread](glossary.md#class-thread) gives three [relations](glossary.md#relation) of sections 2 and 3 as [edges](glossary.md#edge), one after another: a [concept](glossary.md#concept) has its [extension](glossary.md#extension), a [set](glossary.md#set) [includes](glossary.md#includes) a set, a set has an [element](glossary.md#element).

<a id="line-5.0"></a>**5.0** *Definition.* A **[class-thread edge](glossary.md#class-thread-edge)** is an [edge](glossary.md#edge) of one of three [types](glossary.md#type): [initiation](glossary.md#initiation), [propagation](glossary.md#propagation) or [termination](glossary.md#termination).

<a id="line-5.1"></a>**5.1** *Definition.* An **[initiation](glossary.md#initiation)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a [concept node](glossary.md#concept-node) to a [set node](glossary.md#set-node). It [claims](glossary.md#claim): the [set](glossary.md#set) of the [target](glossary.md#target) is the [extension](glossary.md#extension) of the [concept](glossary.md#concept) of the [source](glossary.md#source). Tapestry's [name](glossary.md#name) for the [type](glossary.md#type) is `IS_THE_CONCEPT_FOR`.

<a id="line-5.11"></a>**5.11** *Requirement.* Every [concept node](glossary.md#concept-node) is the [source](glossary.md#source) of exactly one [initiation](glossary.md#initiation) [edge](glossary.md#edge). This is the counterpart of 3.21: one [concept](glossary.md#concept), one [extension](glossary.md#extension).

<a id="line-5.12"></a>**5.12** *Definition.* Where a [concept node](glossary.md#concept-node) is the [source](glossary.md#source) of exactly one [initiation](glossary.md#initiation) [edge](glossary.md#edge), the [target](glossary.md#target) of that edge is the **[superset](glossary.md#superset)** of the concept node.

<a id="line-5.13"></a>**5.13** *Convention.* "[Superset](glossary.md#superset)" is used only as that noun: one [set node](glossary.md#set-node) for each [concept node](glossary.md#concept-node). For the [relation](glossary.md#relation) between two [sets](glossary.md#set) this treatise uses "[includes](glossary.md#includes)" ([2.4](#line-2.4)).

<a id="line-5.14"></a>**5.14** *Theorem ([5.12](#line-5.12), [4.13](#line-4.13)).* Every [superset](glossary.md#superset) is a [set node](glossary.md#set-node). A set node need not be a superset.

<a id="line-5.15"></a>**5.15** *Convention.* In the examples from here on, "dog" [names](glossary.md#name) a [concept](glossary.md#concept), "the dog [node](glossary.md#node)" its [concept node](glossary.md#concept-node), "all dogs" the [superset](glossary.md#superset) of that node, and "the [set](glossary.md#set) of all dogs" the set that superset [stands for](glossary.md#stands-for).

<a id="line-5.2"></a>**5.2** *Definition.* A **[propagation](glossary.md#propagation)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a [set node](glossary.md#set-node) to a set node. It [claims](glossary.md#claim): the [set](glossary.md#set) of the [source](glossary.md#source) [includes](glossary.md#includes) the set of the [target](glossary.md#target). Tapestry's [name](glossary.md#name) for the [type](glossary.md#type) is `IS_A_SUPERSET_OF`, to be read as "includes".

<a id="line-5.21"></a>**5.21** *Theorem ([5.2](#line-5.2), [2.42](#line-2.42)).* The [relation](glossary.md#relation) that [propagation](glossary.md#propagation) [edges](glossary.md#edge) [claim](glossary.md#claim) is one that [chains](glossary.md#chains).

<a id="line-5.3"></a>**5.3** *Definition.* A **[termination](glossary.md#termination)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a [set node](glossary.md#set-node) to any [node](glossary.md#node). It [claims](glossary.md#claim): the [target](glossary.md#target) is an [element](glossary.md#element) of the [set](glossary.md#set) of the [source](glossary.md#source). Tapestry's [name](glossary.md#name) for the [type](glossary.md#type) is `HAS_ELEMENT`.

<a id="line-5.31"></a>**5.31** *Observation.* The [relation](glossary.md#relation) that [termination](glossary.md#termination) [edges](glossary.md#edge) [claim](glossary.md#claim) does not [chain](glossary.md#chains).

*Case. Let the [set](glossary.md#set) of T have one [element](glossary.md#element), the [set node](glossary.md#set-node) S, and the set of S one element, the [node](glossary.md#node) x. A [termination](glossary.md#termination) [edge](glossary.md#edge) [runs from](glossary.md#runs-from) T to S and another from S to x. As in 2.5, x is not an element of the set of T.*

<a id="line-5.32"></a>**5.32** *Convention.* The direction of a [class-thread edge](glossary.md#class-thread-edge) is fixed by its [type](glossary.md#type). An [initiation](glossary.md#initiation) [edge](glossary.md#edge) [runs from](glossary.md#runs-from) the [concept node](glossary.md#concept-node). A [propagation](glossary.md#propagation) edge runs from the [node](glossary.md#node) of the [including](glossary.md#includes) [set](glossary.md#set). A [termination](glossary.md#termination) edge runs from the node of the set to the [element](glossary.md#element). Direction has nothing to do with authorship: which [author](glossary.md#author) [states](glossary.md#states) an edge is settled by each wire format, not here.

<a id="line-5.4"></a>**5.4** *Definition.* A **[class thread](glossary.md#class-thread)** is a [path](glossary.md#path) made of one [initiation](glossary.md#initiation) [edge](glossary.md#edge), then any number of [propagation](glossary.md#propagation) edges, possibly none, then one [termination](glossary.md#termination) edge.

*Example. A [class thread](glossary.md#class-thread) [runs from](glossary.md#runs-from) the dog [node](glossary.md#node) to all dogs, then to all Irish setters, then to Spot. Its [edges](glossary.md#edge) are an [initiation](glossary.md#initiation), a [propagation](glossary.md#propagation) and a [termination](glossary.md#termination).*

<a id="line-5.41"></a>**5.41** *Theorem ([5.1](#line-5.1), [5.2](#line-5.2), [5.3](#line-5.3), [2.43](#line-2.43), [3.27](#line-3.27), [4.21](#line-4.21)).* If a [class thread](glossary.md#class-thread) whose every [edge](glossary.md#edge) the [observer](glossary.md#observer) [accepts](glossary.md#accepts) [runs from](glossary.md#runs-from) [concept node](glossary.md#concept-node) N to [node](glossary.md#node) x, then x is an [instance](glossary.md#instance) of the [concept](glossary.md#concept) of N. The [termination](glossary.md#termination) edge [claims](glossary.md#claim) that x is an [element](glossary.md#element) of a [set](glossary.md#set). Each [propagation](glossary.md#propagation) edge claims that the set before [includes](glossary.md#includes) that set, so x is an element of every set back along the [path](glossary.md#path) ([2.43](#line-2.43)). The [initiation](glossary.md#initiation) edge claims that the first of those sets is the [extension](glossary.md#extension).

<a id="line-5.42"></a>**5.42** *Theorem ([5.1](#line-5.1), [5.2](#line-5.2), [5.3](#line-5.3), [2.42](#line-2.42), [2.5](#line-2.5)).* Among [paths](glossary.md#path) made only of [class-thread edges](glossary.md#class-thread-edge), those of the form in 5.4 are the only ones whose [claims](glossary.md#claim) [entail](glossary.md#entails) that the last [node](glossary.md#node) is an [instance](glossary.md#instance) of the [concept](glossary.md#concept) of the first. Only an [initiation](glossary.md#initiation) [edge](glossary.md#edge) claims anything of a concept, so the path must begin with one. [Propagation](glossary.md#propagation) edges may follow in any number, since inclusion [chains](glossary.md#chains). The first [termination](glossary.md#termination) edge reaches an [element](glossary.md#element), and [membership](glossary.md#membership) does not chain, so no later edge adds a claim about that [extension](glossary.md#extension).

<a id="line-5.43"></a>**5.43** *Axiom.* In a [tapestry](glossary.md#tapestry), [statements](glossary.md#statement) [place](glossary.md#places) a [node](glossary.md#node) in an [extension](glossary.md#extension) only by way of a [class thread](glossary.md#class-thread). With 5.41 and 4.5: x is an [instance](glossary.md#instance) of the [concept](glossary.md#concept) of N exactly when a class thread whose every [edge](glossary.md#edge) the [observer](glossary.md#observer) [accepts](glossary.md#accepts) [runs from](glossary.md#runs-from) N to x.

<a id="line-5.44"></a>**5.44** *Requirement.* Wherever the [statements](glossary.md#statement) of a [tapestry](glossary.md#tapestry) [place](glossary.md#places) a [node](glossary.md#node) in the [extension](glossary.md#extension) of the [concept](glossary.md#concept) of a [concept node](glossary.md#concept-node) N ([4.05](#line-4.05)), a [class thread](glossary.md#class-thread) [runs from](glossary.md#runs-from) N to the node.

<a id="line-5.5"></a>**5.5** *Definition.* The **[concept graph](glossary.md#concept-graph)** of a [concept node](glossary.md#concept-node) is the [graph](glossary.md#graph) made of every [node](glossary.md#node) and every [edge](glossary.md#edge) that [lies on](glossary.md#lies-on) some [class thread](glossary.md#class-thread) running from it.

<a id="line-5.6"></a>**5.6** *Theorem ([3.31](#line-3.31), [5.2](#line-5.2)).* Let N [stand for](glossary.md#stands-for) C and M for D. If C [subsumes](glossary.md#subsumes) D, the [extension](glossary.md#extension) of D is a [subset](glossary.md#subset) of the extension of C. A [propagation](glossary.md#propagation) [edge](glossary.md#edge) from the [superset](glossary.md#superset) of N to the superset of M [claims](glossary.md#claim) exactly that.

<a id="line-5.61"></a>**5.61** *Theorem ([3.32](#line-3.32), [5.6](#line-5.6)).* That [edge](glossary.md#edge) [claims](glossary.md#claim) less than [subsumption](glossary.md#subsumes). It claims that every [instance](glossary.md#instance) of D is an instance of C, which is what subsumption guarantees ([3.31](#line-3.31)). It does not claim that C subsumes D.

## 6. Vertical integration

<a id="line-6"></a>**6** [Vertical integration](glossary.md#vertical-integration) ties [concept nodes](glossary.md#concept-node) together with [class-thread edges](glossary.md#class-thread-edge), and only one of its two forms makes the [instances](glossary.md#instance) of one [concept](glossary.md#concept) instances of the other.

<a id="line-6.0"></a>**6.0** *Definition.* A [node](glossary.md#node) **[belongs to](glossary.md#belongs-to)** a [concept node](glossary.md#concept-node) when it lies in that node's [concept graph](glossary.md#concept-graph) ([5.5](#line-5.5)), or is one of its [property nodes](glossary.md#property-node) or its [schema node](glossary.md#schema-node) ([7.01](#line-7.01), [7.21](#line-7.21)). Two concept nodes are **[integrated](glossary.md#integrated)** when an [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a node that belongs to one to a node that belongs to the other.

<a id="line-6.1"></a>**6.1** *Definition.* **[Vertical integration](glossary.md#vertical-integration)** is integration by a [propagation](glossary.md#propagation) [edge](glossary.md#edge) or a [termination](glossary.md#termination) edge.

<a id="line-6.11"></a>**6.11** *Definition.* Integration **[by subset](glossary.md#by-subset)** is by a [propagation](glossary.md#propagation) [edge](glossary.md#edge) from a [set node](glossary.md#set-node) that [belongs to](glossary.md#belongs-to) one [concept node](glossary.md#concept-node) to a set node that belongs to the other.

*Example. A [propagation](glossary.md#propagation) [edge](glossary.md#edge) [runs from](glossary.md#runs-from) all dogs to all Irish setters.*

<a id="line-6.12"></a>**6.12** *Definition.* Integration **[by element](glossary.md#by-element)** is by a [termination](glossary.md#termination) [edge](glossary.md#edge) from a [set node](glossary.md#set-node) that [belongs to](glossary.md#belongs-to) one [concept node](glossary.md#concept-node) to a [node](glossary.md#node) that belongs to the other. The plainest case is a [target](glossary.md#target) that is itself a concept node.

*Example. A [termination](glossary.md#termination) [edge](glossary.md#edge) [runs from](glossary.md#runs-from) all dog breeds to the Irish setter [node](glossary.md#node).*

<a id="line-6.2"></a>**6.2** *Theorem ([5.4](#line-5.4), [5.41](#line-5.41), [5.43](#line-5.43)).* Let N [stand for](glossary.md#stands-for) C and M for D. If a [path](glossary.md#path) of [propagation](glossary.md#propagation) [edges](glossary.md#edge) that the [observer](glossary.md#observer) [accepts](glossary.md#accepts) [runs from](glossary.md#runs-from) the [superset](glossary.md#superset) of N to the superset of M, every [instance](glossary.md#instance) of D is an instance of C. Any accepted [class thread](glossary.md#class-thread) from M to a [node](glossary.md#node) can be reached from N instead, by way of that path.

<a id="line-6.21"></a>**6.21** *Theorem ([5.43](#line-5.43)).* The [instances](glossary.md#instance) of the [concept](glossary.md#concept) of N are exactly the [targets](glossary.md#target) of [accepted](glossary.md#accepts) [termination](glossary.md#termination) [edges](glossary.md#edge) whose [source](glossary.md#source) is the [superset](glossary.md#superset) of N, or a [set node](glossary.md#set-node) to which a [path](glossary.md#path) of accepted [propagation](glossary.md#propagation) edges [runs from](glossary.md#runs-from) that superset.

<a id="line-6.22"></a>**6.22** *Theorem ([5.42](#line-5.42)).* Integration [by element](glossary.md#by-element) has no such consequence. If x is an [instance](glossary.md#instance) of D, and the [node](glossary.md#node) M that [stands for](glossary.md#stands-for) D is an instance of a third [concept](glossary.md#concept) E, nothing [entails](glossary.md#entails) that x is an instance of E.

*Example. Spot is an [instance](glossary.md#instance) of Irish setter, and the Irish setter [node](glossary.md#node) is an instance of dog breed. Spot is not thereby an instance of dog breed.*

<a id="line-6.23"></a>**6.23** *Observation.* A [propagation](glossary.md#propagation) [edge](glossary.md#edge) from the [superset](glossary.md#superset) of N to the superset of M may be [true](glossary.md#true) where C does not [subsume](glossary.md#subsumes) D. Where C subsumes D, what the edge [claims](glossary.md#claim) holds over any [set](glossary.md#set) ([3.31](#line-3.31)). Where C does not, it holds only by which [things](glossary.md#thing) are [instances](glossary.md#instance) of D, and [statements](glossary.md#statement) that [place](glossary.md#places) one more [node](glossary.md#node) in the [extension](glossary.md#extension) of D may [conflict](glossary.md#conflict) with the edge ([9.03](#line-9.03)).

*Case. Let pet of Alice be a [concept](glossary.md#concept), and let every pet of Alice be a dog. A [propagation](glossary.md#propagation) [edge](glossary.md#edge) [runs from](glossary.md#runs-from) all dogs to all pets of Alice, and what it [claims](glossary.md#claim) is [true](glossary.md#true) ([5.2](#line-5.2)). Dog does not [subsume](glossary.md#subsumes) pet of Alice, since to be a dog is no [condition](glossary.md#condition) of being a pet of Alice. Now let a [termination](glossary.md#termination) edge run from all pets of Alice to Tom, and let another [statement](glossary.md#statement) claim that Tom is not an [element](glossary.md#element) of the [set](glossary.md#set) of all dogs ([4.03](#line-4.03)). The three statements [conflict](glossary.md#conflict) ([2.43](#line-2.43), [9.03](#line-9.03)), and no [view](glossary.md#view) has all three ([9.12](#line-9.12)). With Irish setter instead of pet of Alice, true statements cannot bring this about: every Irish setter is a dog over any set ([3.31](#line-3.31)).*

<a id="line-6.3"></a>**6.3** *Theorem ([2.32](#line-2.32), [5.3](#line-5.3)).* A [node](glossary.md#node) may be an [element](glossary.md#element) of several [sets](glossary.md#set), and so an [instance](glossary.md#instance) of several [concepts](glossary.md#concept). Nothing limits a [thing](glossary.md#thing) to one set.

*Example. Spot is an [instance](glossary.md#instance) of animal, of dog and of Irish setter.*

<a id="line-6.4"></a>**6.4** *Convention.* "Vertical" [names](glossary.md#name) the direction of a [class thread](glossary.md#class-thread), drawn with the [concept node](glossary.md#concept-node) at the top and the [element](glossary.md#element) at the bottom. "Up" is toward the concept node.

## 7. Properties and horizontal integration

<a id="line-7"></a>**7** [Horizontal integration](glossary.md#horizontal-integration) makes the [instances](glossary.md#instance) of one [concept](glossary.md#concept) the [allowed values](glossary.md#allowed-value) of a [property](glossary.md#property) of another.

<a id="line-7.0"></a>**7.0** *Definition.* A **[property](glossary.md#property)** of a [concept](glossary.md#concept) is a named [relation](glossary.md#relation) that holds from each [instance](glossary.md#instance) of the concept to at most one [thing](glossary.md#thing). That thing is the instance's **[value](glossary.md#value)** for the property.

*Example. Breed is a [property](glossary.md#property) of dog. Spot's [value](glossary.md#value) for breed is the Irish setter [node](glossary.md#node).*

<a id="line-7.01"></a>**7.01** *Definition.* A **[property node](glossary.md#property-node)** is a [node](glossary.md#node) that [stands for](glossary.md#stands-for) a [property](glossary.md#property). A **[property-of](glossary.md#property-of)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a property node to a [concept node](glossary.md#concept-node). It [claims](glossary.md#claim): the property is a property of the [concept](glossary.md#concept) of the [target](glossary.md#target). The [source](glossary.md#source) is then one of the target's property nodes. Tapestry's [name](glossary.md#name) for the [type](glossary.md#type) is `IS_A_PROPERTY_OF`. In Tapestry the edge does not reach the concept node in one step: it runs from a property node to the concept's primary property node, or, when the property is nested inside another, to that property's node.

<a id="line-7.02"></a>**7.02** *Theorem ([1.41](#line-1.41), [7.01](#line-7.01)).* A [property node](glossary.md#property-node) is not a [property](glossary.md#property).

<a id="line-7.1"></a>**7.1** *Definition.* The **[range](glossary.md#range)** of a [relation](glossary.md#relation) is a [set](glossary.md#set) to which everything the relation holds to must belong. A [property](glossary.md#property)'s [values](glossary.md#value) are what it holds to ([7.0](#line-7.0)), and an [element](glossary.md#element) of a property's range is an **[allowed value](glossary.md#allowed-value)**.

<a id="line-7.2"></a>**7.2** *Definition.* A [condition](glossary.md#condition) is **[checkable](glossary.md#checkable)** when whether a [node](glossary.md#node) [meets](glossary.md#meets) it is [computed](glossary.md#computed) from the node's [content](glossary.md#content) ([3.002](#line-3.002)). The answer is then the same for every [observer](glossary.md#observer).

<a id="line-7.21"></a>**7.21** *Definition.* The **[schema](glossary.md#schema)** of a [concept](glossary.md#concept) is a [set](glossary.md#set) of [checkable](glossary.md#checkable) [conditions](glossary.md#condition) on [properties](glossary.md#property) that is kept with the concept: for each property, that a [value](glossary.md#value) lies in the [range](glossary.md#range), and for some properties, that a value is present. A value is present in a [node](glossary.md#node) when a [statement](glossary.md#statement) in its [content](glossary.md#content) [claims](glossary.md#claim) that the property holds from the node to some [thing](glossary.md#thing) ([7.0](#line-7.0)). Each condition of the schema is one of the concept's conditions ([3.1](#line-3.1)). The schema need not hold every condition of the concept, nor every checkable one. Meeting the schema makes no node an [instance](glossary.md#instance): that is settled as 4.5 says. A **[schema node](glossary.md#schema-node)** is a node that [stands for](glossary.md#stands-for) a schema. A **[schema-of](glossary.md#schema-of)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a schema node to a [concept node](glossary.md#concept-node). It claims: the schema is the schema of the concept of the [target](glossary.md#target), so each of its conditions is one of that concept's conditions. Tapestry's [name](glossary.md#name) for the [type](glossary.md#type) is `IS_THE_JSON_SCHEMA_FOR`.

<a id="line-7.22"></a>**7.22** *Definition.* A [node](glossary.md#node) is **[valid](glossary.md#valid)** for a [concept](glossary.md#concept) when its [content](glossary.md#content) [meets](glossary.md#meets) every [condition](glossary.md#condition) of the concept's [schema](glossary.md#schema).

<a id="line-7.23"></a>**7.23** *Theorem ([3.1](#line-3.1), [3.27](#line-3.27), [7.21](#line-7.21), [7.22](#line-7.22)).* Every [instance](glossary.md#instance) of a [concept](glossary.md#concept) is [valid](glossary.md#valid) for it. An instance [satisfies](glossary.md#satisfies) the concept ([3.27](#line-3.27)), so it [meets](glossary.md#meets) every [condition](glossary.md#condition) in the [intension](glossary.md#intension) ([3.1](#line-3.1)), and the conditions of the [schema](glossary.md#schema) are among those ([7.21](#line-7.21)).

<a id="line-7.24"></a>**7.24** *Observation.* The converse fails. That a [node](glossary.md#node) is [valid](glossary.md#valid) for a [concept](glossary.md#concept) does not [entail](glossary.md#entails) that it is an [instance](glossary.md#instance) of it.

*Case. Let the [schema](glossary.md#schema) of dog have one [condition](glossary.md#condition): that a [value](glossary.md#value) for breed is present. An [author](glossary.md#author) makes a [node](glossary.md#node) whose [content](glossary.md#content) gives a value for breed, and no [statement](glossary.md#statement) that the [observer](glossary.md#observer) [accepts](glossary.md#accepts) [places](glossary.md#places) that node in the [extension](glossary.md#extension) of dog. The node is [valid](glossary.md#valid) for dog. By 4.5 it is not an [instance](glossary.md#instance) of dog.*

<a id="line-7.25"></a>**7.25** *Theorem ([3.27](#line-3.27), [4.05](#line-4.05), [7.21](#line-7.21), [7.23](#line-7.23)).* Let a [schema-of](glossary.md#schema-of) [edge](glossary.md#edge) [run from](glossary.md#runs-from) a [schema node](glossary.md#schema-node) to a [concept node](glossary.md#concept-node) N, and let the [content](glossary.md#content) of a [node](glossary.md#node) x not [meet](glossary.md#meets) some [condition](glossary.md#condition) of the [schema](glossary.md#schema) that the [source](glossary.md#source) [stands for](glossary.md#stands-for). Then the schema-of edge and any [statements](glossary.md#statement) that [place](glossary.md#places) x in the [extension](glossary.md#extension) of the [concept](glossary.md#concept) of N are not all [true](glossary.md#true). If they were, x would be an [instance](glossary.md#instance) of the concept ([4.05](#line-4.05), [3.27](#line-3.27)) and the schema would be the concept's ([7.21](#line-7.21)), so x would be [valid](glossary.md#valid) ([7.23](#line-7.23)), and its content shows that it is not. Which of them is [false](glossary.md#false) is not [computed](glossary.md#computed). Either x is placed where it does not belong, or the schema has a condition that is none of the concept's. To say which is a [judgement](glossary.md#judgement) ([3.01](#line-3.01)). No [observer](glossary.md#observer) [accepts](glossary.md#accepts) them all ([9.35](#line-9.35)).

*Example. A [termination](glossary.md#termination) [edge](glossary.md#edge) [runs from](glossary.md#runs-from) all dog breeds to Spot. The [schema](glossary.md#schema) kept with dog breed has one [condition](glossary.md#condition): that a [value](glossary.md#value) for country of origin is present. Spot's [content](glossary.md#content) has no such value. Either the termination edge is [false](glossary.md#false) and Spot is no dog breed, or the [schema-of](glossary.md#schema-of) edge is false and being a dog breed does not take a country of origin.*

<a id="line-7.3"></a>**7.3** *Definition.* An **[enumeration](glossary.md#enumeration)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a [set node](glossary.md#set-node) to a [property node](glossary.md#property-node). It [claims](glossary.md#claim): the [set](glossary.md#set) of the [source](glossary.md#source) is the [range](glossary.md#range) of the [property](glossary.md#property) the [target](glossary.md#target) [stands for](glossary.md#stands-for). Tapestry's [name](glossary.md#name) for the [type](glossary.md#type) is `ENUMERATES`.

<a id="line-7.31"></a>**7.31** *Definition.* **[Horizontal integration](glossary.md#horizontal-integration)** is integration by an [enumeration](glossary.md#enumeration) [edge](glossary.md#edge): its [source](glossary.md#source) is a [set node](glossary.md#set-node) that [belongs to](glossary.md#belongs-to) one [concept node](glossary.md#concept-node), and its [target](glossary.md#target) is a [property node](glossary.md#property-node) of the other.

*Example. An [enumeration](glossary.md#enumeration) [edge](glossary.md#edge) [runs from](glossary.md#runs-from) all dog breeds to the breed [node](glossary.md#node), which is a [property node](glossary.md#property-node) of the dog node. Spot's [value](glossary.md#value) for breed must be an [instance](glossary.md#instance) of dog breed. The Irish setter node is one.*

<a id="line-7.32"></a>**7.32** *Theorem ([7.3](#line-7.3), [7.1](#line-7.1), [5.1](#line-5.1), [3.27](#line-3.27), [4.4](#line-4.4)).* Where the [observer](glossary.md#observer) [accepts](glossary.md#accepts) an [enumeration](glossary.md#enumeration) [edge](glossary.md#edge) from the [superset](glossary.md#superset) of N to a [property node](glossary.md#property-node), every [allowed value](glossary.md#allowed-value) of that [property](glossary.md#property) is an [instance](glossary.md#instance) of the [concept](glossary.md#concept) of N. A [value](glossary.md#value) is therefore a [node](glossary.md#node), and may be a [concept node](glossary.md#concept-node) with a [concept graph](glossary.md#concept-graph) of its own.

<a id="line-7.33"></a>**7.33** *Theorem ([4.6](#line-4.6), [4.61](#line-4.61)).* The [allowed values](glossary.md#allowed-value) kept in the [content](glossary.md#content) of a [property node](glossary.md#property-node) or a [schema node](glossary.md#schema-node) are a [copy](glossary.md#copy). They are remade whenever the enumerating [set node](glossary.md#set-node) comes to [stand for](glossary.md#stands-for) a different [set](glossary.md#set).

<a id="line-7.34"></a>**7.34** *Theorem ([5.0](#line-5.0), [6.1](#line-6.1), [7.31](#line-7.31)).* Vertical and [horizontal integration](glossary.md#horizontal-integration) differ by the [type](glossary.md#type) of [edge](glossary.md#edge) and not by the [source](glossary.md#source): one [set node](glossary.md#set-node) may be the source of both. A vertical edge [claims](glossary.md#claim) that a [set](glossary.md#set) [includes](glossary.md#includes) a set, or has an [element](glossary.md#element). A horizontal edge claims that a set is the [range](glossary.md#range) of a [property](glossary.md#property).

<a id="line-7.4"></a>**7.4** *Convention.* "Horizontal" means across, from the [concept graph](glossary.md#concept-graph) of one [concept node](glossary.md#concept-node) to a [property node](glossary.md#property-node) of another, neither up nor down a [class thread](glossary.md#class-thread).

*Example. The Irish setter [node](glossary.md#node) comes up twice in what is [stated](glossary.md#states) about Spot. Vertically, a [termination](glossary.md#termination) [edge](glossary.md#edge) [runs from](glossary.md#runs-from) all Irish setters to Spot. Horizontally, Spot's [value](glossary.md#value) for breed is the Irish setter node, which is an [instance](glossary.md#instance) of dog breed.*

![The running example: 8 nodes, 8 edges](figures/running-example.svg)

*The running example · 8 [nodes](glossary.md#node), 8 [edges](glossary.md#edge)*

Read down for [vertical integration](glossary.md#vertical-integration) and across for horizontal. The Irish setter [node](glossary.md#node) is reached twice. A [propagation](glossary.md#propagation) [edge](glossary.md#edge) [runs from](glossary.md#runs-from) all dogs to its [superset](glossary.md#superset), which [claims](glossary.md#claim) that every Irish setter is a dog. Only a [kind-of](glossary.md#kind-of) edge ([16.0](#line-16.0)) would claim that Irish setter is [a kind of](glossary.md#a-kind-of) dog ([5.61](#line-5.61)). A [termination](glossary.md#termination) edge runs from all dog breeds to the node itself, which makes it an [instance](glossary.md#instance) of dog breed. The dashed line is the [property-of](glossary.md#property-of) edge of 7.01.

## 8. Well-formedness

<a id="line-8"></a>**8** A [tapestry](glossary.md#tapestry) is [well-formed](glossary.md#well-formed) when it [fulfils](glossary.md#fulfils) nine [requirements](glossary.md#requirement). One of them, that there be no [orphans](glossary.md#orphan), [entails](glossary.md#entails) a [loop](glossary.md#loop), and another entails one as short as a loop can be.

<a id="line-8.0"></a>**8.0** *Definition.* A **[requirement](glossary.md#requirement)** is what a line with that label demands of a [tapestry](glossary.md#tapestry). A tapestry **[fulfils](glossary.md#fulfils)** a requirement when what the requirement demands is [true](glossary.md#true) of it. A tapestry is **[well-formed](glossary.md#well-formed)** when it fulfils requirements 5.11, 5.44, 8.1, 8.21, 8.24, 8.25, 8.4, 8.5 and 8.51.

<a id="line-8.01"></a>**8.01** *Axiom.* A [tapestry](glossary.md#tapestry) need not be [well-formed](glossary.md#well-formed). A [concept node](glossary.md#concept-node) may lack its [superset](glossary.md#superset), and a [node](glossary.md#node) may be an [instance](glossary.md#instance) of no [concept](glossary.md#concept). Failures of a [requirement](glossary.md#requirement) are to be found and reported. No [statement](glossary.md#statement) is kept out because of them.

<a id="line-8.1"></a>**8.1** *Requirement.* No two [nodes](glossary.md#node) have the same [address](glossary.md#address), and no node has two addresses. Two nodes may still [stand for](glossary.md#stands-for) one [thing](glossary.md#thing) ([9.4](#line-9.4)).

<a id="line-8.2"></a>**8.2** *Definition.* An **[orphan](glossary.md#orphan)** is a [node](glossary.md#node) that is an [instance](glossary.md#instance) of no [concept](glossary.md#concept).

<a id="line-8.21"></a>**8.21** *Requirement.* There are no [orphans](glossary.md#orphan).

<a id="line-8.22"></a>**8.22** *Theorem ([8.21](#line-8.21), [4.13](#line-4.13), [4.22](#line-4.22), [7.01](#line-7.01), [7.21](#line-7.21)).* In a [well-formed](glossary.md#well-formed) [tapestry](glossary.md#tapestry), every [concept node](glossary.md#concept-node), [set node](glossary.md#set-node), [property node](glossary.md#property-node) and [schema node](glossary.md#schema-node), and every [node](glossary.md#node) given over to an [explicit](glossary.md#explicit) [edge](glossary.md#edge), is an [instance](glossary.md#instance) of some [concept](glossary.md#concept).

<a id="line-8.23"></a>**8.23** *Definition.* A **[meta-concept](glossary.md#meta-concept)** is a [concept](glossary.md#concept) whose [instances](glossary.md#instance) are [nodes](glossary.md#node) that a [tapestry](glossary.md#tapestry)'s own structure is made of. Tapestry's documents [name](glossary.md#name) nine. Five [admit](glossary.md#admits) exactly the nodes of one [sort](glossary.md#sort) of this treatise: "[class thread](glossary.md#class-thread) header" admits the [concept nodes](glossary.md#concept-node), "[superset](glossary.md#superset)" the supersets ([5.12](#line-5.12)), "[set](glossary.md#set)" the [set nodes](glossary.md#set-node), "[property](glossary.md#property)" the [property nodes](glossary.md#property-node) and "JSON [schema](glossary.md#schema)" the [schema nodes](glossary.md#schema-node). A sixth, "relationship", admits the nodes given over to [explicit](glossary.md#explicit) [edges](glossary.md#edge) ([4.22](#line-4.22)). A seventh, "relationship type", admits the [relation nodes](glossary.md#relation-node) ([13.0](#line-13.0)). The other two, "node type" and "list", admit nodes that this treatise does not treat.

<a id="line-8.24"></a>**8.24** *Requirement.* Every [superset](glossary.md#superset) is an [instance](glossary.md#instance) of the [meta-concept](glossary.md#meta-concept) named "superset".

<a id="line-8.25"></a>**8.25** *Requirement.* Every [concept node](glossary.md#concept-node) is an [instance](glossary.md#instance) of the [meta-concept](glossary.md#meta-concept) named "[class thread](glossary.md#class-thread) header".

<a id="line-8.3"></a>**8.3** *Theorem ([8.21](#line-8.21), [5.43](#line-5.43), [4.33](#line-4.33), [1.24](#line-1.24)).* In a [well-formed](glossary.md#well-formed) [tapestry](glossary.md#tapestry) there is a [loop](glossary.md#loop) of [concept nodes](glossary.md#concept-node). Take any concept node. By 8.21 it is an [instance](glossary.md#instance) of some [concept](glossary.md#concept), and by 5.43 that concept has a concept node. That [node](glossary.md#node) is in turn an instance of some concept, and so on. This is a [sequence](glossary.md#sequence) of concept nodes, each an instance of the concept of the next. The tapestry is [finite](glossary.md#finite), so some node comes up twice. From its first appearance to its second, the sequence is a loop.

<a id="line-8.31"></a>**8.31** *Theorem ([8.25](#line-8.25), [5.43](#line-5.43)).* In a [well-formed](glossary.md#well-formed) [tapestry](glossary.md#tapestry) there is a [loop](glossary.md#loop) of a single [concept node](glossary.md#concept-node). By 8.25 every concept node is an [instance](glossary.md#instance) of the [meta-concept](glossary.md#meta-concept) named "[class thread](glossary.md#class-thread) header", and by 5.43 that meta-concept has a concept node. So that [node](glossary.md#node) is an instance of the [concept](glossary.md#concept) it [stands for](glossary.md#stands-for). It need not be the only one: wherever every concept node is an instance of some other concept as well, the concept node of that concept is an instance of its own concept too.

<a id="line-8.32"></a>**8.32** *Theorem ([2.31](#line-2.31), [4.14](#line-4.14)).* The [loop](glossary.md#loop) of 8.31 is not a loop under [membership](glossary.md#membership), which 2.3 excludes. The [concept node](glossary.md#concept-node) is an [element](glossary.md#element) of a [set](glossary.md#set) of [nodes](glossary.md#node). It is not that set, and it is not the [concept](glossary.md#concept).

<a id="line-8.33"></a>**8.33** *Theorem ([8.24](#line-8.24), [5.14](#line-5.14), [8.23](#line-8.23)).* A [well-formed](glossary.md#well-formed) [tapestry](glossary.md#tapestry) has a further [loop](glossary.md#loop). The [superset](glossary.md#superset) of the [meta-concept](glossary.md#meta-concept) named "superset" is itself a superset. By 8.24 it is an [instance](glossary.md#instance) of that meta-concept, and so an [element](glossary.md#element) of the [set](glossary.md#set) it [stands for](glossary.md#stands-for). Where a tapestry also [states](glossary.md#states) that the set of all [set nodes](glossary.md#set-node) [includes](glossary.md#includes) the set of all supersets, as Tapestry's glossary does, the same follows for the superset of the meta-concept named "set". Again no set is an element of itself: the element is a [node](glossary.md#node).

<a id="line-8.34"></a>**8.34** *Theorem ([8.21](#line-8.21), [5.43](#line-5.43), [4.22](#line-4.22), [4.33](#line-4.33)).* If every [edge](glossary.md#edge) of a [well-formed](glossary.md#well-formed) [tapestry](glossary.md#tapestry) were [explicit](glossary.md#explicit), there would be a [loop](glossary.md#loop) of [termination](glossary.md#termination) edges, each [placing](glossary.md#places) the [node](glossary.md#node) given over to the next. An explicit edge has a node given over to it. By 8.21 that node is an [instance](glossary.md#instance) of some [concept](glossary.md#concept), which by 5.43 takes a termination edge to it. That edge would be explicit too, and would need another, and the tapestry is [finite](glossary.md#finite). The loop is avoided wherever one of these termination edges is left [implicit](glossary.md#implicit), which is the default ([4.23](#line-4.23)).

<a id="line-8.4"></a>**8.4** *Requirement.* Take any [concept node](glossary.md#concept-node) N, any [node](glossary.md#node) that [statements](glossary.md#statement) of the [tapestry](glossary.md#tapestry) [place](glossary.md#places) in the [extension](glossary.md#extension) of the [concept](glossary.md#concept) of N, and any [schema node](glossary.md#schema-node) from which a [schema-of](glossary.md#schema-of) [edge](glossary.md#edge) runs to N. The [content](glossary.md#content) of the node [meets](glossary.md#meets) every [condition](glossary.md#condition) of the [schema](glossary.md#schema) that the schema node [stands for](glossary.md#stands-for). This is demanded of all that is [stated](glossary.md#states), whether or not an [observer](glossary.md#observer) [accepts](glossary.md#accepts) it. Among the statements that one observer accepts it cannot fail ([9.35](#line-9.35)).

<a id="line-8.5"></a>**8.5** *Requirement.* At most one [schema-of](glossary.md#schema-of) [edge](glossary.md#edge) runs to any [concept node](glossary.md#concept-node).

<a id="line-8.51"></a>**8.51** *Requirement.* Every [concept node](glossary.md#concept-node) has a **[short name](glossary.md#short-name)**, by which its [values](glossary.md#value) are marked in the [content](glossary.md#content) of a [node](glossary.md#node). No two concept nodes of one [author](glossary.md#author) have the same short name. The need comes from 6.3: one node may be an [instance](glossary.md#instance) of several [concepts](glossary.md#concept), and its content must keep each concept's values apart.

## 9. Authors, observers and trust

<a id="line-9"></a>**9** The [observer](glossary.md#observer) kept fixed since 3.01 is one of many, so every [extension](glossary.md#extension) in a [tapestry](glossary.md#tapestry) is an extension for someone.

<a id="line-9.0"></a>**9.0** *Axiom.* Any [author](glossary.md#author) may [state](glossary.md#states) anything about anything. Nothing prevents a [statement](glossary.md#statement) being made, and no one can prevent statements being made about them.

<a id="line-9.01"></a>**9.01** *Definition.* Two [statements](glossary.md#statement) **[contradict](glossary.md#contradict)** each other when one [claims](glossary.md#claim) that a [relation](glossary.md#relation) holds from a to b and the other claims that it does not ([4.03](#line-4.03)).

<a id="line-9.02"></a>**9.02** *Theorem ([9.0](#line-9.0), [4.02](#line-4.02)).* [Statements](glossary.md#statement) that [contradict](glossary.md#contradict) each other may both be [on record](glossary.md#on-record). Neither removes the other.

<a id="line-9.03"></a>**9.03** *Definition.* [Statements](glossary.md#statement) **[conflict](glossary.md#conflict)** when they cannot all be [true](glossary.md#true): their [claims](glossary.md#claim), taken together with what is [computed](glossary.md#computed) from the [content](glossary.md#content) of [nodes](glossary.md#node) ([3.002](#line-3.002)), [entail](glossary.md#entails) that a [relation](glossary.md#relation) both holds and does not hold from one [thing](glossary.md#thing) to another. Two statements that [contradict](glossary.md#contradict) each other conflict. Three or more may conflict where no two of them contradict each other.

*Example. One [statement](glossary.md#statement) [claims](glossary.md#claim) that the [set](glossary.md#set) of all dogs [includes](glossary.md#includes) the set of all Irish setters. A second claims that Spot is an [element](glossary.md#element) of the set of all Irish setters. A third claims that Spot is not an element of the set of all dogs. No two of these [contradict](glossary.md#contradict) each other. The first two [entail](glossary.md#entails) what the third denies ([2.43](#line-2.43)).*

<a id="line-9.11"></a>**9.11** *Definition.* The **[view](glossary.md#view)** of an [observer](glossary.md#observer) is the [set](glossary.md#set) of [statements](glossary.md#statement) of the [tapestry](glossary.md#tapestry) that the observer [accepts](glossary.md#accepts) ([4.04](#line-4.04)).

<a id="line-9.12"></a>**9.12** *Axiom.* No [statements](glossary.md#statement) in a [view](glossary.md#view) [conflict](glossary.md#conflict) ([9.03](#line-9.03)). In particular, no two of them [contradict](glossary.md#contradict) each other ([9.01](#line-9.01)).

<a id="line-9.13"></a>**9.13** *Axiom.* Nothing is decided when a [statement](glossary.md#statement) is made. Whether it is [accepted](glossary.md#accepts) is decided by each [observer](glossary.md#observer), for that observer's [view](glossary.md#view) alone.

<a id="line-9.2"></a>**9.2** *Definition.* For each [observer](glossary.md#observer) and each [author](glossary.md#author) there is a **[degree of trust](glossary.md#degree-of-trust)**: one position on a scale from none to full.

<a id="line-9.21"></a>**9.21** *Axiom.* [Degrees of trust](glossary.md#degree-of-trust) are [computed](glossary.md#computed) ([3.002](#line-3.002)). A [stated](glossary.md#states) [procedure](glossary.md#procedure), the **[method](glossary.md#method)**, yields them from the [statements](glossary.md#statement) that [authors](glossary.md#author) make about one another. No one assigns them.

<a id="line-9.22"></a>**9.22** *Axiom.* Whether an [observer](glossary.md#observer) [accepts](glossary.md#accepts) a [statement](glossary.md#statement) depends only on the statements of the [tapestry](glossary.md#tapestry) and on that observer's [degrees of trust](glossary.md#degree-of-trust) in their [authors](glossary.md#author). How it depends is for the [method](glossary.md#method) to say.

<a id="line-9.23"></a>**9.23** *Theorem ([9.21](#line-9.21), [9.22](#line-9.22)).* Trust and acceptance depend on each other. Trust is [computed](glossary.md#computed) from [statements](glossary.md#statement), and which statements count depends on trust. A [method](glossary.md#method) must therefore yield both together: a [view](glossary.md#view) and a [set](glossary.md#set) of [degrees of trust](glossary.md#degree-of-trust) that agree with each other. How it does so lies outside this treatise.

<a id="line-9.24"></a>**9.24** *Theorem ([9.21](#line-9.21), [4.0](#line-4.0), [4.02](#line-4.02)).* A [degree of trust](glossary.md#degree-of-trust), once [stated](glossary.md#states), is a [statement](glossary.md#statement) like any other. It has an [author](glossary.md#author), and its being stated does not [entail](glossary.md#entails) that it is [true](glossary.md#true).

<a id="line-9.3"></a>**9.3** *Theorem ([4.5](#line-4.5), [9.11](#line-9.11), [9.12](#line-9.12)).* In one [view](glossary.md#view) each [set node](glossary.md#set-node) [stands for](glossary.md#stands-for) exactly one [set](glossary.md#set). Its [elements](glossary.md#element) are the [nodes](glossary.md#node) that the [statements](glossary.md#statement) of that view [place](glossary.md#places) there.

<a id="line-9.31"></a>**9.31** *Theorem ([9.3](#line-9.3), [5.1](#line-5.1), [4.52](#line-4.52)).* The [extension](glossary.md#extension) of a [concept](glossary.md#concept), in a [tapestry](glossary.md#tapestry), is relative to a [view](glossary.md#view). Two [observers](glossary.md#observer) may have different extensions for one [concept node](glossary.md#concept-node). Nothing in the tapestry decides between them.

<a id="line-9.32"></a>**9.32** *Axiom.* No [view](glossary.md#view) is privileged. No [extension](glossary.md#extension), no [degree of trust](glossary.md#degree-of-trust) and no count is [true](glossary.md#true) apart from some [observer](glossary.md#observer)'s view.

<a id="line-9.33"></a>**9.33** *Theorem ([2.2](#line-2.2), [9.3](#line-9.3), [9.12](#line-9.12)).* Within one [view](glossary.md#view), [membership](glossary.md#membership) is [definite](glossary.md#definite), as 2.2 requires. Two views may answer differently. Disagreement is possible between views and never within one.

<a id="line-9.34"></a>**9.34** *Theorem ([4.11](#line-4.11)).* Two [things](glossary.md#thing) do not vary from [view](glossary.md#view) to view. One is the definitions of this treatise, which fix what "[element](glossary.md#element)", "[subset](glossary.md#subset)", "[instance](glossary.md#instance)" and "[class thread](glossary.md#class-thread)" mean for every [observer](glossary.md#observer). The other is the [content](glossary.md#content) of each [node](glossary.md#node), which is its [author](glossary.md#author)'s and is the same for all.

<a id="line-9.35"></a>**9.35** *Theorem ([4.21](#line-4.21), [5.41](#line-5.41), [7.25](#line-7.25), [9.03](#line-9.03), [9.12](#line-9.12)).* No [observer](glossary.md#observer) [accepts](glossary.md#accepts) both a [schema-of](glossary.md#schema-of) [edge](glossary.md#edge) to a [concept node](glossary.md#concept-node) N and a [class thread](glossary.md#class-thread) from N to a [node](glossary.md#node) whose [content](glossary.md#content) does not [meet](glossary.md#meets) every [condition](glossary.md#condition) of the [schema](glossary.md#schema) that the edge's [source](glossary.md#source) [stands for](glossary.md#stands-for). The [statements](glossary.md#statement) that [entail](glossary.md#entails) the two [conflict](glossary.md#conflict) ([7.25](#line-7.25), [9.03](#line-9.03)), and a [view](glossary.md#view) has no statements that conflict ([9.12](#line-9.12)). All of them may still be [on record](glossary.md#on-record) ([9.0](#line-9.0)). That is a failure of 8.4, to be found and reported ([8.01](#line-8.01)). An observer accepts the class thread, or the schema-of edge, or neither.

<a id="line-9.4"></a>**9.4** *Axiom.* [Concept nodes](glossary.md#concept-node) by different [authors](glossary.md#author) may [stand for](glossary.md#stands-for) one [concept](glossary.md#concept). Whether two concept nodes do is a [judgement](glossary.md#judgement), made by each [observer](glossary.md#observer).

<a id="line-9.41"></a>**9.41** *Definition.* An **[import](glossary.md#import)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) one [author](glossary.md#author)'s [concept node](glossary.md#concept-node) to another author's. It [claims](glossary.md#claim): the two [nodes](glossary.md#node) [stand for](glossary.md#stands-for) one [concept](glossary.md#concept). Its author is the author of its [source](glossary.md#source). Tapestry's [name](glossary.md#name) for the [type](glossary.md#type) is `IMPORT`.

<a id="line-9.42"></a>**9.42** *Theorem ([9.41](#line-9.41), [5.1](#line-5.1), [3.21](#line-3.21), [2.41](#line-2.41)).* If an [import](glossary.md#import) is [true](glossary.md#true), the [supersets](glossary.md#superset) of the two [nodes](glossary.md#node) [stand for](glossary.md#stands-for) one [set](glossary.md#set), so each of the two sets [includes](glossary.md#includes) the other. Tapestry's documents draw only one of the two inclusions: a [propagation](glossary.md#propagation) [edge](glossary.md#edge) from the superset of the [source](glossary.md#source) to the superset of the [target](glossary.md#target).

<a id="line-9.43"></a>**9.43** *Definition.* A **[supersession](glossary.md#supersession)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) one [author](glossary.md#author)'s [concept node](glossary.md#concept-node) to another author's. It [claims](glossary.md#claim): the [source](glossary.md#source) is to be [adopted](glossary.md#adopts) instead of the [target](glossary.md#target) ([9.5](#line-9.5)). Nothing is removed by it. The target stays [on record](glossary.md#on-record), and the edge is itself [stated](glossary.md#states), for other [observers](glossary.md#observer) to [accept](glossary.md#accepts) or not. Tapestry's [name](glossary.md#name) for the [type](glossary.md#type) is `SUPERCEDES`.

<a id="line-9.5"></a>**9.5** *Definition.* Among the [concept nodes](glossary.md#concept-node) that an [observer](glossary.md#observer) judges to [stand for](glossary.md#stands-for) one [concept](glossary.md#concept), the observer **[adopts](glossary.md#adopts)** one: the [node](glossary.md#node) from whose [superset](glossary.md#superset) the observer takes the [extension](glossary.md#extension), and from whose [schema node](glossary.md#schema-node) the [schema](glossary.md#schema).

<a id="line-9.51"></a>**9.51** *Definition.* **[Loose consensus](glossary.md#loose-consensus)** on a [concept](glossary.md#concept) is the case where [observers](glossary.md#observer), each with a separate [view](glossary.md#view), [adopt](glossary.md#adopts) the same [concept node](glossary.md#concept-node). It is closer the more [elements](glossary.md#element) their [extensions](glossary.md#extension) for that [node](glossary.md#node) share. That it comes about is a hope and not a result: nothing in this treatise [entails](glossary.md#entails) it.

## 11. Lexicons

<a id="line-11"></a>**11** A [lexicon](glossary.md#lexicon) is a [set](glossary.md#set) of [nodes](glossary.md#node) that [stand for](glossary.md#stands-for) words, and a [part of speech](glossary.md#part-of-speech) is a [concept](glossary.md#concept) that [admits](glossary.md#admits) some of those nodes by the positions their words can take in [sentences](glossary.md#sentence).

This section adds terms and changes none of the counts in section 10.

<a id="line-11.0"></a>**11.0** *Definition.* A **[lexicon entry](glossary.md#lexicon-entry)** is a [node](glossary.md#node) ([4.1](#line-4.1)) that [stands for](glossary.md#stands-for) ([1.4](#line-1.4)) a word, or for a [name](glossary.md#name) of more than one word ([1.42](#line-1.42)).

*Example. The dog entry [stands for](glossary.md#stands-for) the word "dog", and the Irish setter entry for the [name](glossary.md#name) "Irish setter". The dog entry is not the dog [node](glossary.md#node), which stands for a [concept](glossary.md#concept) ([4.13](#line-4.13)).*

<a id="line-11.01"></a>**11.01** *Definition.* A [lexicon entry](glossary.md#lexicon-entry) **[is an entry for](glossary.md#is-an-entry-for)** a [node](glossary.md#node) when what the entry [stands for](glossary.md#stands-for) is a [name](glossary.md#name) ([1.42](#line-1.42)) of what the node stands for. For a [concept node](glossary.md#concept-node), that is a name of its [concept](glossary.md#concept) ([4.13](#line-4.13)).

*Example. The Spot entry [is an entry for](glossary.md#is-an-entry-for) the Spot [node](glossary.md#node), and the dog entry for the dog node.*

<a id="line-11.02"></a>**11.02** *Observation.* One entry may be an entry for two [concept nodes](glossary.md#concept-node), and one concept node may have two entries.

*Case. "Work" is a [name](glossary.md#name) of two [concepts](glossary.md#concept), the one in "the work is done" and the one in "they work late". Given a [concept node](glossary.md#concept-node) for each, the work entry [is an entry for](glossary.md#is-an-entry-for) both. "Irish setter" and "red setter" are names of one concept, so the Irish setter entry and the red setter entry are both entries for the Irish setter [node](glossary.md#node).*

<a id="line-11.1"></a>**11.1** *Definition.* A **[lexicon](glossary.md#lexicon)** is a [set](glossary.md#set) ([2.0](#line-2.0)) of [lexicon entries](glossary.md#lexicon-entry).

<a id="line-11.11"></a>**11.11** *Theorem ([2.11](#line-2.11), [4.52](#line-4.52), [11.1](#line-11.1)).* A [lexicon](glossary.md#lexicon) has no order, and a lexicon with one entry more is a different lexicon. A [set node](glossary.md#set-node) that [stands for](glossary.md#stands-for) a lexicon can come to stand for a larger one once further [statements](glossary.md#statement) are made.

<a id="line-11.2"></a>**11.2** *Definition.* A [lexicon](glossary.md#lexicon) **[suffices for](glossary.md#suffices-for)** a [sentence](glossary.md#sentence) ([1.2](#line-1.2)) when the sentence can be split into words and [names](glossary.md#name), each of which an entry of the lexicon [stands for](glossary.md#stands-for).

*Example. A [lexicon](glossary.md#lexicon) with entries for "Spot", "is", "an" and "Irish setter" [suffices for](glossary.md#suffices-for) "Spot is an Irish setter". It suffices as well for "an Irish setter is Spot". The [sentence](glossary.md#sentence) puts its words in order, and a lexicon has no order ([11.11](#line-11.11)).*

<a id="line-11.21"></a>**11.21** *Observation.* A [lexicon](glossary.md#lexicon) may [suffice for](glossary.md#suffices-for) a [sentence](glossary.md#sentence) that is [meaningless](glossary.md#meaningless), and for one that is [false](glossary.md#false).

*Case. A [lexicon](glossary.md#lexicon) with entries for "a", "[concept](glossary.md#concept)", "has", "an" and "[element](glossary.md#element)" [suffices for](glossary.md#suffices-for) "a concept has an element", which is [meaningless](glossary.md#meaningless) ([2.6](#line-2.6), [1.33](#line-1.33)). One with entries for "Spot", "is", "a" and "cat" suffices for "Spot is a cat", which is [false](glossary.md#false).*

<a id="line-11.3"></a>**11.3** *Definition.* A **[part of speech](glossary.md#part-of-speech)** is a [concept](glossary.md#concept) ([3.0](#line-3.0)) one of whose [conditions](glossary.md#condition) ([3.02](#line-3.02)) is to be a [lexicon entry](glossary.md#lexicon-entry). Its other conditions are about the positions in [sentences](glossary.md#sentence) that the entry's word or [name](glossary.md#name) can take.

*Example. Noun, verb, adjective and adverb are [parts of speech](glossary.md#part-of-speech). One [condition](glossary.md#condition) of verb is that the entry's word can take the position of "eat" in "dogs eat". Like dog breed ([3.5](#line-3.5)), part of speech can itself be taken as a [concept](glossary.md#concept), and noun and verb are among its [instances](glossary.md#instance).*

<a id="line-11.31"></a>**11.31** *Theorem ([3.1](#line-3.1), [3.27](#line-3.27), [11.3](#line-11.3)).* Every [instance](glossary.md#instance) of a [part of speech](glossary.md#part-of-speech) is a [lexicon entry](glossary.md#lexicon-entry).

<a id="line-11.32"></a>**11.32** *Theorem ([3.3](#line-3.3), [3.31](#line-3.31), [11.3](#line-11.3)).* If the only [condition](glossary.md#condition) of a [concept](glossary.md#concept) is to be a [lexicon entry](glossary.md#lexicon-entry), that concept [subsumes](glossary.md#subsumes) every [part of speech](glossary.md#part-of-speech). Each part of speech is then [a kind of](glossary.md#a-kind-of) it, and over any [set](glossary.md#set) its [extension](glossary.md#extension) [includes](glossary.md#includes) the extension of each part of speech.

*Example. Let the [lexicon entry](glossary.md#lexicon-entry) [node](glossary.md#node) [stand for](glossary.md#stands-for) that [concept](glossary.md#concept). A [propagation](glossary.md#propagation) [edge](glossary.md#edge) from the [superset](glossary.md#superset) of the lexicon entry node to the superset of the verb node [claims](glossary.md#claim) that inclusion for verb. It claims less than the [subsumption](glossary.md#subsumes) ([5.6](#line-5.6), [5.61](#line-5.61)).*

<a id="line-11.33"></a>**11.33** *Observation.* One [lexicon entry](glossary.md#lexicon-entry) may be an [instance](glossary.md#instance) of two [parts of speech](glossary.md#part-of-speech).

*Case. "Work" is in a noun's position in "the work is done" and a verb's in "they work late". Both are written with the same letters in the same order, so they are one word, and the work entry [stands for](glossary.md#stands-for) it. That entry is an [instance](glossary.md#instance) of noun and of verb.*

## 12. Know-how

<a id="line-12"></a>**12** Know-how is what [things](glossary.md#thing) [call for](glossary.md#calls-for): calling for is a primitive, since nothing said of what is [entails](glossary.md#entails) what should be done, and [barring](glossary.md#bars), [suggesting](glossary.md#suggests), and what a [concept](glossary.md#concept)'s [instances](glossary.md#instance) call for, strictly or [unless excepted](glossary.md#unless-excepted), are defined from it.

This section adds one primitive and two axioms to the counts in section 10.

<a id="line-12.0"></a>**12.0** *Primitive.* A [thing](glossary.md#thing) **[calls for](glossary.md#calls-for)** a [concept](glossary.md#concept) when an act that [satisfies](glossary.md#satisfies) the concept should be done about the thing.

*Example. A pan of burning oil [calls for](glossary.md#calls-for) covering it with a lid. The [concept](glossary.md#concept) [admits](glossary.md#admits) acts: each covering of that pan with a lid [satisfies](glossary.md#satisfies) it.*

<a id="line-12.01"></a>**12.01** *Axiom.* Whether a [thing](glossary.md#thing) [calls for](glossary.md#calls-for) a [concept](glossary.md#concept) is a [judgement](glossary.md#judgement) ([3.001](#line-3.001)). For one [observer](glossary.md#observer) the question is [definite](glossary.md#definite), as in 3.01, and two observers may answer differently.

<a id="line-12.02"></a>**12.02** *Observation.* [Statements](glossary.md#statement) about what a [thing](glossary.md#thing) is do not [entail](glossary.md#entails) what it [calls for](glossary.md#calls-for).

*Case. Two cooks [accept](glossary.md#accepts) the same [statements](glossary.md#statement) about a pan: it holds oil, the oil is burning, a lid lies beside it. One judges that the pan [calls for](glossary.md#calls-for) the lid, and the other that it calls for water. Each [judgement](glossary.md#judgement) is [definite](glossary.md#definite) for the one who makes it ([12.01](#line-12.01)). The statements they both accept are the same, so those statements [entail](glossary.md#entails) neither judgement.*

<a id="line-12.03"></a>**12.03** *Axiom.* What a [thing](glossary.md#thing) [calls for](glossary.md#calls-for) can be done together. For all the [concepts](glossary.md#concept) a thing calls for, there are acts, one [satisfying](glossary.md#satisfies) each, that can all be done.

<a id="line-12.1"></a>**12.1** *Definition.* A [thing](glossary.md#thing) **[bars](glossary.md#bars)** a [concept](glossary.md#concept) when it [calls for](glossary.md#calls-for) refraining from every act that [satisfies](glossary.md#satisfies) the concept.

*Example. A pan of burning oil [bars](glossary.md#bars) pouring water on it.*

<a id="line-12.11"></a>**12.11** *Theorem ([12.03](#line-12.03), [12.1](#line-12.1), [9.03](#line-9.03)).* A [thing](glossary.md#thing) that [bars](glossary.md#bars) a [concept](glossary.md#concept) does not [call for](glossary.md#calls-for) it. An act that [satisfies](glossary.md#satisfies) the concept cannot be done together with refraining from every such act, so by 12.03 the thing does not call for both. A [statement](glossary.md#statement) that a thing calls for a concept and a statement that it bars the concept therefore [conflict](glossary.md#conflict) ([9.03](#line-9.03)).

<a id="line-12.2"></a>**12.2** *Definition.* A [thing](glossary.md#thing) **[suggests](glossary.md#suggests)** a [concept](glossary.md#concept) when it [calls for](glossary.md#calls-for) considering the concept.

*Example. Smoke under a door [suggests](glossary.md#suggests) fire. It [calls for](glossary.md#calls-for) considering whether there is a fire, and for nothing more.*

<a id="line-12.21"></a>**12.21** *Theorem ([4.05](#line-4.05), [4.5](#line-4.5), [12.2](#line-12.2)).* [Suggesting](glossary.md#suggests) [places](glossary.md#places) nothing. That a [thing](glossary.md#thing) suggests a [concept](glossary.md#concept) [claims](glossary.md#claim) that something should be considered, and [entails](glossary.md#entails) of no thing that it is an [instance](glossary.md#instance) of the concept. Only [statements](glossary.md#statement) whose claims entail [membership](glossary.md#membership) place a [node](glossary.md#node) ([4.05](#line-4.05)), and in a [tapestry](glossary.md#tapestry) only placing makes a node an instance ([4.5](#line-4.5)).

<a id="line-12.3"></a>**12.3** *Definition.* A [concept](glossary.md#concept) C **[prescribes](glossary.md#prescribes)** a concept D when every [instance](glossary.md#instance) of C [calls for](glossary.md#calls-for) D. C **[forbids](glossary.md#forbids)** D when every instance of C [bars](glossary.md#bars) D, and C **[points to](glossary.md#points-to)** D when every instance of C [suggests](glossary.md#suggests) D.

*Example. Burning oil [forbids](glossary.md#forbids) pouring water on it.*

<a id="line-12.31"></a>**12.31** *Theorem ([12.3](#line-12.3), [6.2](#line-6.2)).* Whatever a [concept](glossary.md#concept) [prescribes](glossary.md#prescribes), [forbids](glossary.md#forbids) or [points to](glossary.md#points-to), so does every concept whose [instances](glossary.md#instance) are all instances of it. In a [tapestry](glossary.md#tapestry) that is so wherever a [path](glossary.md#path) of [accepted](glossary.md#accepts) [propagation](glossary.md#propagation) [edges](glossary.md#edge) [runs from](glossary.md#runs-from) the [superset](glossary.md#superset) of the first concept's [node](glossary.md#node) to the superset of the second's ([6.2](#line-6.2)).

<a id="line-12.32"></a>**12.32** *Theorem ([12.11](#line-12.11), [12.3](#line-12.3)).* No [concept](glossary.md#concept) that has an [instance](glossary.md#instance) both [prescribes](glossary.md#prescribes) and [forbids](glossary.md#forbids) one concept. Its instance would [call for](glossary.md#calls-for) the concept and [bar](glossary.md#bars) it, which no [thing](glossary.md#thing) does ([12.11](#line-12.11)).

<a id="line-12.4"></a>**12.4** *Definition.* In a [view](glossary.md#view), a [concept](glossary.md#concept) E is **[narrower](glossary.md#narrower)** than a concept C when the [statements](glossary.md#statement) of the view [entail](glossary.md#entails) that every [instance](glossary.md#instance) of E is an instance of C, and do not entail that every instance of C is an instance of E.

<a id="line-12.41"></a>**12.41** *Definition.* In a [view](glossary.md#view), a [concept](glossary.md#concept) C [prescribes](glossary.md#prescribes) D **[unless excepted](glossary.md#unless-excepted)** when every [instance](glossary.md#instance) of C [calls for](glossary.md#calls-for) D, except the instances of [narrower](glossary.md#narrower) concepts that, in that view, [forbid](glossary.md#forbids) D, strictly or unless excepted, or are [stated](glossary.md#states) not to prescribe D ([4.03](#line-4.03)), and except the [things](glossary.md#thing) that, in that view, [bar](glossary.md#bars) D or are stated not to call for D. Forbidding and [pointing to](glossary.md#points-to), unless excepted, are defined in the same way. Forbidding D gives way to a narrower concept that prescribes D or is stated not to forbid it, and to a thing that calls for D or is stated not to bar it. Pointing to D gives way to a narrower concept stated not to point to it, and to a thing stated not to [suggest](glossary.md#suggests) it.

*Example. Fire [prescribes](glossary.md#prescribes) water [unless excepted](glossary.md#unless-excepted). Burning oil is [narrower](glossary.md#narrower) than fire and [forbids](glossary.md#forbids) water. A pan of burning oil [bars](glossary.md#bars) water, and a wastebasket of burning paper [calls for](glossary.md#calls-for) it.*

<a id="line-12.42"></a>**12.42** *Theorem ([12.4](#line-12.4), [12.41](#line-12.41), [9.03](#line-9.03)).* A [concept](glossary.md#concept) that [prescribes](glossary.md#prescribes) D [unless excepted](glossary.md#unless-excepted) does not [conflict](glossary.md#conflict) with a [narrower](glossary.md#narrower) concept that [forbids](glossary.md#forbids) D. The first [claims](glossary.md#claim) nothing of the narrower concept's [instances](glossary.md#instance), and the second claims nothing of any other [thing](glossary.md#thing).

<a id="line-12.43"></a>**12.43** *Observation.* Two [concepts](glossary.md#concept), neither [narrower](glossary.md#narrower) than the other, may [prescribe](glossary.md#prescribes) and [forbid](glossary.md#forbids) one concept [unless excepted](glossary.md#unless-excepted), and [meet](glossary.md#meets) at a [thing](glossary.md#thing) that is an [instance](glossary.md#instance) of both. The [statements](glossary.md#statement) that [place](glossary.md#places) the thing then [conflict](glossary.md#conflict) with the two.

*Case. An electrical fire [forbids](glossary.md#forbids) water [unless excepted](glossary.md#unless-excepted), and a fire in a wastebasket [prescribes](glossary.md#prescribes) it unless excepted. A lamp falls into a wastebasket and [sets](glossary.md#set) it alight. That fire is an [instance](glossary.md#instance) of both [concepts](glossary.md#concept), and neither concept is [narrower](glossary.md#narrower) than the other, so neither [statement](glossary.md#statement) excepts the other's instances. The fire would [call for](glossary.md#calls-for) water and [bar](glossary.md#bars) it, which no [thing](glossary.md#thing) does ([12.11](#line-12.11)). A statement about a concept narrower than both, such as an electrical fire in a wastebasket, settles which holds there.*

<a id="line-12.5"></a>**12.5** *Definition.* A **[prescription](glossary.md#prescription)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a [concept node](glossary.md#concept-node) to a concept node. It [claims](glossary.md#claim): the [concept](glossary.md#concept) of the [source](glossary.md#source) [prescribes](glossary.md#prescribes) the concept of the [target](glossary.md#target). A **[prohibition](glossary.md#prohibition)** edge claims that it [forbids](glossary.md#forbids) it, and a **[suggestion](glossary.md#suggestion)** edge that it [points to](glossary.md#points-to) it. Each of the three [types](glossary.md#type) has a second form, which claims the same [unless excepted](glossary.md#unless-excepted). Tapestry has no [names](glossary.md#name) for these types yet.

<a id="line-12.51"></a>**12.51** *Theorem ([5.0](#line-5.0), [5.43](#line-5.43), [12.5](#line-12.5)).* No [edge](glossary.md#edge) of the [types](glossary.md#type) in 12.5 [places](glossary.md#places) a [node](glossary.md#node). [Statements](glossary.md#statement) place a node in an [extension](glossary.md#extension) only by way of a [class thread](glossary.md#class-thread) ([5.43](#line-5.43)), and none of these edges is a [class-thread edge](glossary.md#class-thread-edge) ([5.0](#line-5.0)).

## 13. Relations

<a id="line-13"></a>**13** A [relation](glossary.md#relation) can have a [node](glossary.md#node), whose [name](glossary.md#name) is the [type](glossary.md#type) of the [edges](glossary.md#edge) that [claim](glossary.md#claim) it, and an [inverse](glossary.md#inverse), a [domain](glossary.md#domain), a [range](glossary.md#range) and a [lift](glossary.md#lift) from a [concept](glossary.md#concept); [things](glossary.md#thing) related three or more at a time [fill](glossary.md#fill) the [slots](glossary.md#slots) of a [frame](glossary.md#frame).

This section adds terms and changes none of the counts in section 10.

<a id="line-13.0"></a>**13.0** *Definition.* A **[relation node](glossary.md#relation-node)** is a [node](glossary.md#node) that [stands for](glossary.md#stands-for) a [relation](glossary.md#relation) ([1.1](#line-1.1)). Its [name](glossary.md#name) is the [type](glossary.md#type) of the [edges](glossary.md#edge) that [claim](glossary.md#claim) the relation ([4.2](#line-4.2)). For short, **[the relation of](glossary.md#the-relation-of)** a relation node is the relation it stands for.

*Example. The trained-under [node](glossary.md#node) [stands for](glossary.md#stands-for) the [relation](glossary.md#relation) that holds from a person to whoever trained them. An [edge](glossary.md#edge) of [type](glossary.md#type) "trained under" from the Alice node to the Bob node [claims](glossary.md#claim) that Alice trained under Bob.*

<a id="line-13.01"></a>**13.01** *Theorem ([1.41](#line-1.41), [13.0](#line-13.0)).* A [relation node](glossary.md#relation-node) is not a [relation](glossary.md#relation).

<a id="line-13.02"></a>**13.02** *Theorem ([7.0](#line-7.0), [7.01](#line-7.01), [13.0](#line-13.0)).* Every [property node](glossary.md#property-node) is a [relation node](glossary.md#relation-node). A [property](glossary.md#property) is a [relation](glossary.md#relation) ([7.0](#line-7.0)), and a property node [stands for](glossary.md#stands-for) it ([7.01](#line-7.01)).

<a id="line-13.1"></a>**13.1** *Definition.* The **[inverse](glossary.md#inverse)** of a [relation](glossary.md#relation) is the relation that holds from b to a exactly when the first holds from a to b.

*Example. "[Includes](glossary.md#includes)" is the [inverse](glossary.md#inverse) of "is a [subset](glossary.md#subset) of" ([2.4](#line-2.4)). "Trained" is the inverse of "trained under".*

<a id="line-13.11"></a>**13.11** *Theorem ([1.21](#line-1.21), [13.1](#line-13.1)).* A [statement](glossary.md#statement) that a [relation](glossary.md#relation) holds from a to b [entails](glossary.md#entails) that its [inverse](glossary.md#inverse) holds from b to a. The inverse of the inverse of a relation is the relation itself.

<a id="line-13.12"></a>**13.12** *Definition.* An **[inverse-of](glossary.md#inverse-of)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a [relation node](glossary.md#relation-node) to a relation node. It [claims](glossary.md#claim): the [relation](glossary.md#relation) of the [target](glossary.md#target) is the [inverse](glossary.md#inverse) of the relation of the [source](glossary.md#source). Tapestry has no [name](glossary.md#name) for the [type](glossary.md#type) yet.

<a id="line-13.2"></a>**13.2** *Definition.* In a [statement](glossary.md#statement) that a [relation](glossary.md#relation) holds, or does not hold, from a to b ([4.03](#line-4.03)), a is the statement's **[subject](glossary.md#subject)** and b its **[object](glossary.md#object)**.

*Example. In "Spot chases the cat next door", Spot is the [subject](glossary.md#subject) and the cat the [object](glossary.md#object). "The cat next door is chased by Spot" [states](glossary.md#states) the [inverse](glossary.md#inverse), and its subject is the cat.*

<a id="line-13.21"></a>**13.21** *Theorem ([13.11](#line-13.11), [13.2](#line-13.2)).* A [statement](glossary.md#statement) of a [relation](glossary.md#relation) from a to b and a statement of its [inverse](glossary.md#inverse) from b to a [entail](glossary.md#entails) each other, and the [subject](glossary.md#subject) of each is the [object](glossary.md#object) of the other.

<a id="line-13.3"></a>**13.3** *Definition.* The **[domain](glossary.md#domain)** of a [relation](glossary.md#relation) is a [set](glossary.md#set) to which everything the relation holds from must belong. Its [range](glossary.md#range) is the set of 7.1: a set to which everything it holds to must belong.

<a id="line-13.31"></a>**13.31** *Definition.* A **[domain-of](glossary.md#domain-of)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a [set node](glossary.md#set-node) to a [relation node](glossary.md#relation-node). It [claims](glossary.md#claim): the [set](glossary.md#set) of the [source](glossary.md#source) is the [domain](glossary.md#domain) of the [relation](glossary.md#relation) of the [target](glossary.md#target). A **[range-of](glossary.md#range-of)** edge runs from a set node to a relation node that is not a [property node](glossary.md#property-node), and claims in the same way that the set of the source is the relation's [range](glossary.md#range). A [property](glossary.md#property)'s range is claimed by an [enumeration](glossary.md#enumeration) edge ([7.3](#line-7.3)). Tapestry has no [names](glossary.md#name) for these [types](glossary.md#type) yet.

<a id="line-13.32"></a>**13.32** *Theorem ([4.2](#line-4.2), [9.03](#line-9.03), [13.3](#line-13.3), [13.31](#line-13.31)).* An [edge](glossary.md#edge) of a [relation](glossary.md#relation)'s [type](glossary.md#type) whose [source](glossary.md#source) [node](glossary.md#node) is not an [element](glossary.md#element) of the [set](glossary.md#set) of a [domain-of](glossary.md#domain-of) edge to that relation's node [conflicts](glossary.md#conflict) with the domain-of edge. The same holds of an edge whose [target](glossary.md#target) is not an element of the set of a [range-of](glossary.md#range-of) edge.

*Example. Let the [set](glossary.md#set) of all people be the [domain](glossary.md#domain) and the [range](glossary.md#range) of "trained under". An [edge](glossary.md#edge) of that [type](glossary.md#type) from the Alice [node](glossary.md#node) to a rock's node [conflicts](glossary.md#conflict) with the [range-of](glossary.md#range-of) edge.*

<a id="line-13.4"></a>**13.4** *Definition.* The **[lift](glossary.md#lift)** of a [relation](glossary.md#relation) holds from a [concept](glossary.md#concept) C to a [thing](glossary.md#thing) b when the relation holds from every [instance](glossary.md#instance) of C to b.

*Example. The [lift](glossary.md#lift) of "fears" holds from the [concept](glossary.md#concept) cat to Spot when every cat fears Spot.*

<a id="line-13.41"></a>**13.41** *Definition.* The [lift](glossary.md#lift) of a [relation](glossary.md#relation) holds from C to b [unless excepted](glossary.md#unless-excepted), in a [view](glossary.md#view), in the way of 12.41: it holds from every [instance](glossary.md#instance) of C to b, except the instances of [narrower](glossary.md#narrower) [concepts](glossary.md#concept) ([12.4](#line-12.4)) from which, in that view, the lift is [stated](glossary.md#states) not to hold to b, and except the [things](glossary.md#thing) from which, in that view, the relation is stated not to hold to b ([4.03](#line-4.03)).

*Example. The [lift](glossary.md#lift) of "fears" holds from cat to Spot [unless excepted](glossary.md#unless-excepted). Cats raised with dogs are [narrower](glossary.md#narrower) than cats, and the [view](glossary.md#view) [states](glossary.md#states) that the lift does not hold from them to Spot. Tom, a cat raised with dogs, need not fear Spot, and neither need Felix, of whom the view states that he does not fear Spot.*

<a id="line-13.42"></a>**13.42** *Theorem ([4.03](#line-4.03), [4.05](#line-4.05), [9.03](#line-9.03), [13.4](#line-13.4)).* Where the [lift](glossary.md#lift) of a [relation](glossary.md#relation) holds from C to b, with no exception, a [statement](glossary.md#statement) that the relation does not hold from a [node](glossary.md#node) to b [conflicts](glossary.md#conflict) with it and with the statements that [place](glossary.md#places) the node in the [extension](glossary.md#extension) of C. Only a lift that holds [unless excepted](glossary.md#unless-excepted) gives way to statements about [narrower](glossary.md#narrower) [concepts](glossary.md#concept).

<a id="line-13.43"></a>**13.43** *Theorem ([12.3](#line-12.3), [13.4](#line-13.4)).* [Prescribing](glossary.md#prescribes), [forbidding](glossary.md#forbids) and [pointing to](glossary.md#points-to) are the [lifts](glossary.md#lift) of [calling for](glossary.md#calls-for), [barring](glossary.md#bars) and [suggesting](glossary.md#suggests).

<a id="line-13.5"></a>**13.5** *Definition.* A **[frame](glossary.md#frame)** is a [concept](glossary.md#concept) whose [instances](glossary.md#instance) each have exactly one [value](glossary.md#value) for each of two or more of its [properties](glossary.md#property) ([7.0](#line-7.0)), its **[slots](glossary.md#slots)**. [Things](glossary.md#thing) **[fill](glossary.md#fill)** a frame when an instance of the frame has them as its values.

*Example. Giving is a [frame](glossary.md#frame) with three [slots](glossary.md#slots): the giver, the gift and the one given to. Ann gives Bo a book when an [instance](glossary.md#instance) of giving has Ann, the book and Bo as its [values](glossary.md#value).*

<a id="line-13.51"></a>**13.51** *Theorem ([1.1](#line-1.1), [4.2](#line-4.2), [4.4](#line-4.4), [13.5](#line-13.5)).* A [relation](glossary.md#relation) holds from one [thing](glossary.md#thing) to a thing ([1.1](#line-1.1)), so no [edge](glossary.md#edge) relates three ([4.2](#line-4.2)). A [frame](glossary.md#frame) relates any number, and in a [tapestry](glossary.md#tapestry) each [instance](glossary.md#instance) of a frame is a [node](glossary.md#node) ([4.4](#line-4.4)), about which [statements](glossary.md#statement) can be made as about any node: when it happened, why, who says so.

## 14. Time

<a id="line-14"></a>**14** [Moments](glossary.md#moment) [lie on](glossary.md#lies-on) [timelines](glossary.md#timeline) and are ordered by [earlier than](glossary.md#earlier-than); a [period](glossary.md#period) is the moments from a [start](glossary.md#start) to a [finish](glossary.md#finish); what holds for a while is an [instance](glossary.md#instance) of a [frame](glossary.md#frame) with a [period slot](glossary.md#period-slot); and every [statement](glossary.md#statement) is made at a moment, so a [record](glossary.md#record) can be read [as of](glossary.md#as-of) any moment.

This section adds one primitive and three axioms to the counts in section 10.

<a id="line-14.0"></a>**14.0** *Primitive.* A **[moment](glossary.md#moment)** is a point in time, and a **[timeline](glossary.md#timeline)** is a line of moments. Of two moments on one timeline, one may be **[earlier than](glossary.md#earlier-than)** the other.

*Example. The [moment](glossary.md#moment) Spot was born is [earlier than](glossary.md#earlier-than) the moment he first barked. A story has a [timeline](glossary.md#timeline) of its own, on which the hero's wedding may be earlier than the journey.*

<a id="line-14.01"></a>**14.01** *Axiom.* [Earlier than](glossary.md#earlier-than) [chains](glossary.md#chains) ([1.22](#line-1.22)), and no [moment](glossary.md#moment) is earlier than itself.

<a id="line-14.02"></a>**14.02** *Axiom.* [Earlier than](glossary.md#earlier-than) holds only between [moments](glossary.md#moment) of one [timeline](glossary.md#timeline). Of two different moments of one timeline, one is earlier than the other.

<a id="line-14.03"></a>**14.03** *Theorem ([1.24](#line-1.24), [14.01](#line-14.01)).* [Earlier than](glossary.md#earlier-than) has no [loops](glossary.md#loop). A loop of [moments](glossary.md#moment) would, by chaining, make its first moment earlier than itself.

<a id="line-14.04"></a>**14.04** *Definition.* **[Later than](glossary.md#later-than)** is the [inverse](glossary.md#inverse) ([13.1](#line-13.1)) of [earlier than](glossary.md#earlier-than).

<a id="line-14.1"></a>**14.1** *Definition.* A **[period](glossary.md#period)** is a [set](glossary.md#set) ([2.0](#line-2.0)) of [moments](glossary.md#moment) of one [timeline](glossary.md#timeline): those that are neither [earlier than](glossary.md#earlier-than) one moment, the period's **[start](glossary.md#start)**, nor [later than](glossary.md#later-than) another, its **[finish](glossary.md#finish)**, where the start is not later than the finish.

*Example. The year 2010 is a [period](glossary.md#period) of the [calendar](glossary.md#calendar)'s [timeline](glossary.md#timeline). Its [start](glossary.md#start) is the first [moment](glossary.md#moment) of its first day, and its [finish](glossary.md#finish) the last moment of its last day.*

<a id="line-14.11"></a>**14.11** *Definition.* A [period](glossary.md#period) p **[precedes](glossary.md#precedes)** a period q when the [finish](glossary.md#finish) of p is [earlier than](glossary.md#earlier-than) the [start](glossary.md#start) of q. Among some periods, p **[immediately precedes](glossary.md#immediately-precedes)** q when p precedes q and none of them is preceded by p and precedes q.

*Example. Boiling water, then pouring it: among the [periods](glossary.md#period) of the steps, the boiling's period [immediately precedes](glossary.md#immediately-precedes) the pouring's.*

<a id="line-14.12"></a>**14.12** *Theorem ([14.02](#line-14.02), [14.1](#line-14.1), [14.11](#line-14.11)).* Two [periods](glossary.md#period) of one [timeline](glossary.md#timeline) share a [moment](glossary.md#moment), or one of them [precedes](glossary.md#precedes) the other.

<a id="line-14.2"></a>**14.2** *Definition.* A **[period slot](glossary.md#period-slot)** is a [slot](glossary.md#slots) ([13.5](#line-13.5)) whose [values](glossary.md#value) are [periods](glossary.md#period). An [instance](glossary.md#instance) of a [frame](glossary.md#frame) **[spans](glossary.md#spans)** its value for a period slot.

*Example. Living somewhere is a [frame](glossary.md#frame) with three [slots](glossary.md#slots): who lives, where, and when, which is a [period slot](glossary.md#period-slot). Ann's living in Paris [spans](glossary.md#spans) the [period](glossary.md#period) from 2010 to 2015.*

<a id="line-14.21"></a>**14.21** *Theorem ([4.2](#line-4.2), [13.5](#line-13.5), [14.2](#line-14.2)).* An [edge](glossary.md#edge) [claims](glossary.md#claim) that a [relation](glossary.md#relation) holds from one [node](glossary.md#node) to a node, and says nothing of when. An [instance](glossary.md#instance) of a [frame](glossary.md#frame) with one [period slot](glossary.md#period-slot) says when its [values](glossary.md#value) are related: during the [period](glossary.md#period) it [spans](glossary.md#spans).

<a id="line-14.3"></a>**14.3** *Axiom.* Every [statement](glossary.md#statement) is made at one [moment](glossary.md#moment), its **[moment of making](glossary.md#moment-of-making)**. The moments of making of the statements on one [record](glossary.md#record) [lie on](glossary.md#lies-on) one [timeline](glossary.md#timeline).

<a id="line-14.31"></a>**14.31** *Definition.* A [record](glossary.md#record) **[as of](glossary.md#as-of)** a [moment](glossary.md#moment) is the [set](glossary.md#set) of the [statements](glossary.md#statement) on it whose [moment of making](glossary.md#moment-of-making) is not [later than](glossary.md#later-than) that moment. An [observer](glossary.md#observer)'s [view](glossary.md#view) as of a moment is the set of the statements of the view that are in the record as of that moment.

<a id="line-14.32"></a>**14.32** *Theorem ([4.05](#line-4.05), [4.52](#line-4.52), [14.31](#line-14.31)).* [As of](glossary.md#as-of) two [moments](glossary.md#moment), a [set node](glossary.md#set-node) may [stand for](glossary.md#stands-for) two different [sets](glossary.md#set), since [statements](glossary.md#statement) made between them may [place](glossary.md#places) further [nodes](glossary.md#node) in its set.

<a id="line-14.33"></a>**14.33** *Observation.* [As of](glossary.md#as-of) two [moments](glossary.md#moment), the [schema](glossary.md#schema) that a [concept node](glossary.md#concept-node)'s [schema node](glossary.md#schema-node) [stands for](glossary.md#stands-for) may differ.

*Case. An [author](glossary.md#author)'s dog [node](glossary.md#node) has a [schema](glossary.md#schema) that asks each dog for a [name](glossary.md#name). At a second [moment](glossary.md#moment), the author adds a [statement](glossary.md#statement) that it also asks for an owner. [As of](glossary.md#as-of) the first moment the schema asks for a name, and as of the second for a name and an owner. Either the dog node has come to [stand for](glossary.md#stands-for) another [concept](glossary.md#concept) ([3.11](#line-3.11)), or the first schema left a [condition](glossary.md#condition) out ([7.21](#line-7.21)). The [record](glossary.md#record) as of each moment shows what was asked then. Which of the two readings holds is a [judgement](glossary.md#judgement) ([3.01](#line-3.01)).*

## 15. Conditions

<a id="line-15"></a>**15** A [condition](glossary.md#condition) can have a [node](glossary.md#node), which a [condition-of](glossary.md#condition-of) [edge](glossary.md#edge) puts in a [concept](glossary.md#concept)'s [intension](glossary.md#intension); a condition that a [relation](glossary.md#relation) hold to a [thing](glossary.md#thing) makes the relation's [lift](glossary.md#lift) hold because of what the concept asks for; and a [statement](glossary.md#statement) that a concept's conditions are [complete](glossary.md#complete) lets [subsumption](glossary.md#subsumes) be read from them, while only statements [place](glossary.md#places) a node.

This section adds terms and changes none of the counts in section 10.

<a id="line-15.0"></a>**15.0** *Definition.* A **[condition node](glossary.md#condition-node)** is a [node](glossary.md#node) that [stands for](glossary.md#stands-for) a [condition](glossary.md#condition) ([3.02](#line-3.02)). For short, **[the condition of](glossary.md#the-condition-of)** a condition node is the condition it stands for. A **[condition-of](glossary.md#condition-of)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a condition node to a [concept node](glossary.md#concept-node). It [claims](glossary.md#claim): the condition of the [source](glossary.md#source) is in the [intension](glossary.md#intension) of the [concept](glossary.md#concept) of the [target](glossary.md#target). Tapestry has no [name](glossary.md#name) for the [type](glossary.md#type) yet.

*Example. One [condition node](glossary.md#condition-node) [stands for](glossary.md#stands-for) being kept by a person. A [condition-of](glossary.md#condition-of) [edge](glossary.md#edge) from it to the pet [node](glossary.md#node) [claims](glossary.md#claim) that being kept by a person is one of pet's [conditions](glossary.md#condition). A condition node may [state](glossary.md#states) its condition in words alone, as one that says "is cared for as a companion" does.*

<a id="line-15.01"></a>**15.01** *Theorem ([1.41](#line-1.41), [15.0](#line-15.0)).* A [condition node](glossary.md#condition-node) is not a [condition](glossary.md#condition).

<a id="line-15.02"></a>**15.02** *Theorem ([3.1](#line-3.1), [15.0](#line-15.0)).* The [conditions](glossary.md#condition) that [accepted](glossary.md#accepts) [condition-of](glossary.md#condition-of) [edges](glossary.md#edge) give a [concept node](glossary.md#concept-node) are part of the [intension](glossary.md#intension) of its [concept](glossary.md#concept). Nothing requires them to be all of it.

<a id="line-15.1"></a>**15.1** *Definition.* A [condition node](glossary.md#condition-node) is **[relational](glossary.md#relational)** when its [content](glossary.md#content) [names](glossary.md#name) a [relation node](glossary.md#relation-node) ([13.0](#line-13.0)) and a second [node](glossary.md#node). It then [stands for](glossary.md#stands-for) the [condition](glossary.md#condition) met by exactly the [things](glossary.md#thing) from which the [relation](glossary.md#relation) of the first holds to what the second stands for.

*Example. A [relational](glossary.md#relational) [condition node](glossary.md#condition-node) [names](glossary.md#name) the lives-in [node](glossary.md#node) and the Paris node. It [stands for](glossary.md#stands-for) the [condition](glossary.md#condition) met by whatever lives in Paris.*

<a id="line-15.11"></a>**15.11** *Theorem ([3.1](#line-3.1), [3.27](#line-3.27), [13.4](#line-13.4), [15.1](#line-15.1)).* If the [condition](glossary.md#condition) of a [relational](glossary.md#relational) [condition node](glossary.md#condition-node), with [relation](glossary.md#relation) R and a second [node](glossary.md#node) that [stands for](glossary.md#stands-for) b, is in the [intension](glossary.md#intension) of a [concept](glossary.md#concept) C, the [lift](glossary.md#lift) of R holds from C to b. Every [instance](glossary.md#instance) of C [meets](glossary.md#meets) every condition of C ([3.1](#line-3.1), [3.27](#line-3.27)), whichever [things](glossary.md#thing) the instances are.

<a id="line-15.12"></a>**15.12** *Observation.* The converse fails. The [lift](glossary.md#lift) of a [relation](glossary.md#relation) may hold from C to b while no [condition](glossary.md#condition) in the [intension](glossary.md#intension) of C asks for that relation to b.

*Case. Let every pet of Alice eat fish. The [lift](glossary.md#lift) of "eats" holds from pet of Alice to fish. Eating fish is no [condition](glossary.md#condition) of being a pet of Alice: a pet she takes in next week need not eat fish. As in 6.23, the lift is [true](glossary.md#true) only because of which [things](glossary.md#thing) are [instances](glossary.md#instance).*

<a id="line-15.2"></a>**15.2** *Definition.* A [statement](glossary.md#statement) that a [concept node](glossary.md#concept-node)'s [conditions](glossary.md#condition) are **[complete](glossary.md#complete)** [claims](glossary.md#claim) that its [concept](glossary.md#concept) has no conditions but those that [condition-of](glossary.md#condition-of) [edges](glossary.md#edge) to the [node](glossary.md#node) give.

<a id="line-15.21"></a>**15.21** *Theorem ([3.1](#line-3.1), [15.2](#line-15.2)).* Where an [observer](glossary.md#observer) [accepts](glossary.md#accepts) that a [concept node](glossary.md#concept-node)'s [conditions](glossary.md#condition) are [complete](glossary.md#complete), a [thing](glossary.md#thing) [satisfies](glossary.md#satisfies) its [concept](glossary.md#concept), for that observer, exactly when it [meets](glossary.md#meets) each of those conditions.

<a id="line-15.22"></a>**15.22** *Theorem ([3.3](#line-3.3), [15.2](#line-15.2)).* If a [concept node](glossary.md#concept-node)'s [conditions](glossary.md#condition) are [complete](glossary.md#complete), and each of them is a condition of the [concept](glossary.md#concept) of a second [node](glossary.md#node), the concept of the first [subsumes](glossary.md#subsumes) the concept of the second.

*Example. Let pet's [conditions](glossary.md#condition) be [complete](glossary.md#complete): being an animal, and being kept by a person. Pet dog asks for both, and for being a dog. So pet [subsumes](glossary.md#subsumes) pet dog, and pet dog is [a kind of](glossary.md#a-kind-of) pet ([3.3](#line-3.3)).*

<a id="line-15.23"></a>**15.23** *Theorem ([3.01](#line-3.01), [4.5](#line-4.5), [7.2](#line-7.2), [15.21](#line-15.21)).* [Complete](glossary.md#complete) [conditions](glossary.md#condition) do not make [membership](glossary.md#membership) [computed](glossary.md#computed). Whether a [node](glossary.md#node) [meets](glossary.md#meets) a condition is judged, as [satisfying](glossary.md#satisfies) is ([3.01](#line-3.01)), unless the condition is [checkable](glossary.md#checkable) ([7.2](#line-7.2)). In a [tapestry](glossary.md#tapestry) a node is an [instance](glossary.md#instance) only when [accepted](glossary.md#accepts) [statements](glossary.md#statement) [place](glossary.md#places) it ([4.5](#line-4.5)). A [procedure](glossary.md#procedure) that finds that a node meets every condition yields something an [author](glossary.md#author) may [state](glossary.md#states). The node is placed once that is stated, and the statement is that author's.

## 16. Kinds

<a id="line-16"></a>**16** A [kind-of](glossary.md#kind-of) [edge](glossary.md#edge) [states](glossary.md#states) that one [concept](glossary.md#concept) is [a kind of](glossary.md#a-kind-of) another, which [claims](glossary.md#claim) more than a [propagation](glossary.md#propagation) edge; an [observer](glossary.md#observer) who [accepts](glossary.md#accepts) it accepts the [class threads](glossary.md#class-thread) its truth [entails](glossary.md#entails); and a concept that has [satisfying](glossary.md#satisfies) another among its [conditions](glossary.md#condition) is a kind of it.

This section adds one axiom here and one [requirement](glossary.md#requirement), 5.44, to the counts in section 10.

<a id="line-16.0"></a>**16.0** *Definition.* A **[kind-of](glossary.md#kind-of)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a [concept node](glossary.md#concept-node) to a concept node. It [claims](glossary.md#claim): the [concept](glossary.md#concept) of the [source](glossary.md#source) is [a kind of](glossary.md#a-kind-of) the concept of the [target](glossary.md#target) ([3.3](#line-3.3)). Tapestry has no [name](glossary.md#name) for the [type](glossary.md#type) yet.

*Example. A [kind-of](glossary.md#kind-of) [edge](glossary.md#edge) from the Irish setter [node](glossary.md#node) to the dog node [claims](glossary.md#claim) that Irish setter is [a kind of](glossary.md#a-kind-of) dog.*

<a id="line-16.01"></a>**16.01** *Theorem ([3.31](#line-3.31), [3.32](#line-3.32), [5.6](#line-5.6), [5.61](#line-5.61), [16.0](#line-16.0)).* A [kind-of](glossary.md#kind-of) [edge](glossary.md#edge) from M to N [claims](glossary.md#claim) more than a [propagation](glossary.md#propagation) edge from the [superset](glossary.md#superset) of N to the superset of M. If the kind-of edge is [true](glossary.md#true), so is the propagation edge. The converse fails.

<a id="line-16.02"></a>**16.02** *Theorem ([3.31](#line-3.31), [6.23](#line-6.23), [16.0](#line-16.0)).* What a [kind-of](glossary.md#kind-of) [edge](glossary.md#edge) [claims](glossary.md#claim) holds over any [set](glossary.md#set), because of what the two [concepts](glossary.md#concept) ask for. A [propagation](glossary.md#propagation) edge with no kind-of edge beside it may be [true](glossary.md#true) only because of which [things](glossary.md#thing) are [instances](glossary.md#instance) ([6.23](#line-6.23)).

<a id="line-16.1"></a>**16.1** *Theorem ([3.01](#line-3.01), [3.31](#line-3.31), [5.43](#line-5.43), [16.0](#line-16.0)).* An [observer](glossary.md#observer) who [accepts](glossary.md#accepts) a [kind-of](glossary.md#kind-of) [edge](glossary.md#edge) from M to N, and a [class thread](glossary.md#class-thread) from M to a [node](glossary.md#node), accepts a class thread from N to the node as well. Otherwise the observer would judge by 3.31 that the node is an [instance](glossary.md#instance) of the [concept](glossary.md#concept) of N, and by 5.43 that it is not, and for one observer the question is [definite](glossary.md#definite) ([3.01](#line-3.01)). [Requirement](glossary.md#requirement) 5.44 asks that such a class thread be [stated](glossary.md#states).

<a id="line-16.2"></a>**16.2** *Axiom.* If the [condition](glossary.md#condition) of [satisfying](glossary.md#satisfies) a [concept](glossary.md#concept) C is in the [intension](glossary.md#intension) of a concept D, every condition of C is in the intension of D.

<a id="line-16.21"></a>**16.21** *Theorem ([3.3](#line-3.3), [16.2](#line-16.2)).* If [satisfying](glossary.md#satisfies) C is a [condition](glossary.md#condition) of D, C [subsumes](glossary.md#subsumes) D, and D is [a kind of](glossary.md#a-kind-of) C.

*Example. Being an animal, which is the [condition](glossary.md#condition) of [satisfying](glossary.md#satisfies) animal, is a condition of cat. Every condition of animal is then a condition of cat ([16.2](#line-16.2)), so cat is [a kind of](glossary.md#a-kind-of) animal.*

<a id="line-16.3"></a>**16.3** *Theorem ([3.3](#line-3.3), [15.2](#line-15.2), [16.0](#line-16.0)).* Where an [observer](glossary.md#observer) [accepts](glossary.md#accepts) that the [conditions](glossary.md#condition) of a [concept node](glossary.md#concept-node) N are [complete](glossary.md#complete), a [kind-of](glossary.md#kind-of) [edge](glossary.md#edge) from M to N is [true](glossary.md#true), for that observer, exactly when each of those conditions is a condition of the [concept](glossary.md#concept) of M.

## 17. Nodes for one thing

<a id="line-17"></a>**17** A [same-as](glossary.md#same-as) [edge](glossary.md#edge) [claims](glossary.md#claim) that two [nodes](glossary.md#node) [stand for](glossary.md#stands-for) one [thing](glossary.md#thing); a [relation](glossary.md#relation) that [reads through](glossary.md#reads-through) nodes is then claimed of that thing whichever of the nodes its edges use; and an [observer](glossary.md#observer) who takes two [concept nodes](glossary.md#concept-node) to stand for one [concept](glossary.md#concept) takes their [class threads](glossary.md#class-thread) to reach the same nodes.

This section adds terms and changes none of the counts in section 10.

<a id="line-17.0"></a>**17.0** *Definition.* A **[same-as](glossary.md#same-as)** [edge](glossary.md#edge) [runs from](glossary.md#runs-from) a [node](glossary.md#node) to a node. It [claims](glossary.md#claim): the two nodes [stand for](glossary.md#stands-for) one [thing](glossary.md#thing) ([1.4](#line-1.4), [1.12](#line-1.12)). Tapestry has no [name](glossary.md#name) for the [type](glossary.md#type) yet.

*Example. A bootstrap reads an email from Ann Lee and a note that mentions "A. Lee", and makes a [node](glossary.md#node) for each. A [same-as](glossary.md#same-as) [edge](glossary.md#edge) between the two nodes [claims](glossary.md#claim) that they [stand for](glossary.md#stands-for) one person.*

<a id="line-17.01"></a>**17.01** *Theorem ([1.12](#line-1.12), [1.13](#line-1.13), [13.1](#line-13.1), [17.0](#line-17.0)).* The [relation](glossary.md#relation) that a [same-as](glossary.md#same-as) [edge](glossary.md#edge) [claims](glossary.md#claim) is its own [inverse](glossary.md#inverse) ([13.1](#line-13.1)), and it [chains](glossary.md#chains). If a and b [stand for](glossary.md#stands-for) one [thing](glossary.md#thing), so do b and a, and if b and c stand for one thing as well, so do a and c.

<a id="line-17.02"></a>**17.02** *Theorem ([9.41](#line-9.41), [17.0](#line-17.0)).* Between two [concept nodes](glossary.md#concept-node), a [same-as](glossary.md#same-as) [edge](glossary.md#edge) [claims](glossary.md#claim) what an [import](glossary.md#import) edge claims: that they [stand for](glossary.md#stands-for) one [concept](glossary.md#concept). An import edge is drawn between two [authors](glossary.md#author)' [nodes](glossary.md#node), and its author is the author of its [source](glossary.md#source) ([9.41](#line-9.41)).

<a id="line-17.1"></a>**17.1** *Definition.* A [relation](glossary.md#relation) **[reads through](glossary.md#reads-through)** [nodes](glossary.md#node) when an [edge](glossary.md#edge) of its [type](glossary.md#type) from a node to a node [claims](glossary.md#claim) that the relation holds from what the first node [stands for](glossary.md#stands-for) to what the second stands for ([4.41](#line-4.41)).

*Example. "Lives in" [reads through](glossary.md#reads-through) [nodes](glossary.md#node): an [edge](glossary.md#edge) of that [type](glossary.md#type) from the Ann node to the Paris node [claims](glossary.md#claim) that Ann lives in Paris. "Was made by", which holds from a node to its [author](glossary.md#author) ([4.11](#line-4.11)), does not.*

<a id="line-17.11"></a>**17.11** *Theorem ([17.0](#line-17.0), [17.1](#line-17.1)).* Where two [nodes](glossary.md#node) [stand for](glossary.md#stands-for) one [thing](glossary.md#thing), an [edge](glossary.md#edge) of a [relation](glossary.md#relation) that [reads through](glossary.md#reads-through) nodes, from or to either of them, [claims](glossary.md#claim) what the same edge from or to the other would claim.

<a id="line-17.12"></a>**17.12** *Theorem ([7.0](#line-7.0), [9.03](#line-9.03), [17.11](#line-17.11)).* Let a [property](glossary.md#property) [read through](glossary.md#reads-through) [nodes](glossary.md#node). Two [edges](glossary.md#edge) of that property, one from each of two nodes that [stand for](glossary.md#stands-for) one [thing](glossary.md#thing), to [values](glossary.md#value) that are not one thing, [conflict](glossary.md#conflict) with the [same-as](glossary.md#same-as) edge. The property holds from one thing to at most one value ([7.0](#line-7.0)).

*Example. One [node](glossary.md#node) for Ann gives her birth year as 1980, and another gives 1982. A [same-as](glossary.md#same-as) [edge](glossary.md#edge) between them [conflicts](glossary.md#conflict) with the two, and an [observer](glossary.md#observer) [accepts](glossary.md#accepts) at most two of the three [statements](glossary.md#statement).*

<a id="line-17.2"></a>**17.2** *Observation.* A [same-as](glossary.md#same-as) [edge](glossary.md#edge) [places](glossary.md#places) nothing.

*Case. The Ann [node](glossary.md#node) is [placed](glossary.md#places) in the [extension](glossary.md#extension) of client by a [class thread](glossary.md#class-thread), and the A. Lee node is placed in no [concept](glossary.md#concept). A [same-as](glossary.md#same-as) [edge](glossary.md#edge) between them [claims](glossary.md#claim) that they [stand for](glossary.md#stands-for) one person. Its claim [entails](glossary.md#entails) of no node that it is an [element](glossary.md#element) of an extension, so the A. Lee node is still an [instance](glossary.md#instance) of no concept ([4.05](#line-4.05), [4.5](#line-4.5)).*

<a id="line-17.3"></a>**17.3** *Theorem ([3.01](#line-3.01), [5.43](#line-5.43), [17.02](#line-17.02)).* An [observer](glossary.md#observer) who [accepts](glossary.md#accepts) that two [concept nodes](glossary.md#concept-node) [stand for](glossary.md#stands-for) one [concept](glossary.md#concept), by an [import](glossary.md#import) [edge](glossary.md#edge) or a [same-as](glossary.md#same-as) edge, and who accepts a [class thread](glossary.md#class-thread) from one of them to a [node](glossary.md#node), accepts a class thread from the other to that node as well. Otherwise the observer would judge, by 5.43, that the node is an [instance](glossary.md#instance) of the one concept and that it is not, and for one observer the question is [definite](glossary.md#definite) ([3.01](#line-3.01)). [Requirement](glossary.md#requirement) 5.44 asks that such a class thread be [stated](glossary.md#states).

## 18. Existential conditions and edge ends

<a id="line-18"></a>**18** A [relational](glossary.md#relational) [condition](glossary.md#condition) can ask for a [relation](glossary.md#relation) to some [thing](glossary.md#thing) that [satisfies](glossary.md#satisfies) a [concept](glossary.md#concept), on the [record](glossary.md#record) or off it; and a relation may [read through](glossary.md#reads-through) [nodes](glossary.md#node) at one end of its [edges](glossary.md#edge) and not at the other.

This section adds terms and changes none of the counts in section 10. It amends the middle clause of the axiom 4.4, the definition 11.01, and the example under 15.1.

<a id="line-18.0"></a>**18.0** *Definition.* A [relational](glossary.md#relational) [condition node](glossary.md#condition-node) ([15.1](#line-15.1)) whose second [node](glossary.md#node) is a [concept node](glossary.md#concept-node) is **[existential](glossary.md#existential)** when its [content](glossary.md#content) says so. It then [stands for](glossary.md#stands-for) the [condition](glossary.md#condition) met by exactly the [things](glossary.md#thing) from which the [relation](glossary.md#relation) of its [relation node](glossary.md#relation-node) holds to some thing that [satisfies](glossary.md#satisfies) the [concept](glossary.md#concept) of the second node.

*Example. An [existential](glossary.md#existential) [condition node](glossary.md#condition-node) [names](glossary.md#name) the eats [node](glossary.md#node) and the meat node. It [stands for](glossary.md#stands-for) eating some meat: the [condition](glossary.md#condition) met by whatever eats something that [satisfies](glossary.md#satisfies) meat.*

<a id="line-18.01"></a>**18.01** *Theorem ([4.4](#line-4.4), [18.0](#line-18.0)).* The [thing](glossary.md#thing) an [existential](glossary.md#existential) [condition](glossary.md#condition) reaches need not be [on record](glossary.md#on-record). A [concept](glossary.md#concept) may [admit](glossary.md#admits) things off the [record](glossary.md#record) ([4.4](#line-4.4)), and the condition asks only that something [satisfying](glossary.md#satisfies) the concept stand at the far end of the [relation](glossary.md#relation).

<a id="line-18.1"></a>**18.1** *Definition.* A [relation](glossary.md#relation) **[reads through at its source](glossary.md#reads-through-at-its-source)** when an [edge](glossary.md#edge) of its [type](glossary.md#type) [claims](glossary.md#claim) that the relation holds from what the edge's [source](glossary.md#source) [stands for](glossary.md#stands-for). It **[reads through at its target](glossary.md#reads-through-at-its-target)** when the edge claims that the relation holds to what the edge's [target](glossary.md#target) stands for.

*Example. A [termination](glossary.md#termination) [edge](glossary.md#edge) [claims](glossary.md#claim) that its [target](glossary.md#target) is an [element](glossary.md#element) of the [set](glossary.md#set) its [source](glossary.md#source) [stands for](glossary.md#stands-for) ([5.3](#line-5.3)). Its [relation](glossary.md#relation) [reads through at its source](glossary.md#reads-through-at-its-source) and not at its target: the element is the target [node](glossary.md#node) itself.*

<a id="line-18.11"></a>**18.11** *Theorem ([17.1](#line-17.1), [18.1](#line-18.1)).* A [relation](glossary.md#relation) [reads through](glossary.md#reads-through) [nodes](glossary.md#node) ([17.1](#line-17.1)) exactly when it [reads through at its source](glossary.md#reads-through-at-its-source) and at its [target](glossary.md#target).

<a id="line-18.12"></a>**18.12** *Theorem ([17.0](#line-17.0), [18.1](#line-18.1)).* Where two [nodes](glossary.md#node) [stand for](glossary.md#stands-for) one [thing](glossary.md#thing), an [edge](glossary.md#edge) of a [relation](glossary.md#relation) that [reads through at its source](glossary.md#reads-through-at-its-source) [claims](glossary.md#claim), from either node, what the same edge from the other would claim. The same holds at the [target](glossary.md#target), for an edge to either node.

## 19. Contexts

<a id="line-19"></a>**19** A [statement](glossary.md#statement) may [claim](glossary.md#claim) what [holds in](glossary.md#holds-in) a [context](glossary.md#context), such as a story, a plan, a belief or a supposition, and then claims nothing [outright](glossary.md#outright); within one context the treatise's lines hold as they do outright, on the same [nodes](glossary.md#node), and statements of different contexts never [contradict](glossary.md#contradict) each other.

This section adds one primitive and two axioms to the counts in section 10. It amends the axiom 4.03 and the definition 4.32, and rewords the theorem 17.01, so that "[holds in](glossary.md#holds-in)" keeps one meaning.

<a id="line-19.0"></a>**19.0** *Primitive.* A **[context](glossary.md#context)** is something that has [things](glossary.md#thing) so, whether or not they are so: a story, a plan, a belief, a supposition. What a context has so **[holds in](glossary.md#holds-in)** it.

*Example. In a bedtime story, Spot talks. That Spot talks [holds in](glossary.md#holds-in) the story. Spot does not talk.*

<a id="line-19.01"></a>**19.01** *Axiom.* Whatever is [entailed](glossary.md#entails) ([1.21](#line-1.21)) by what [holds in](glossary.md#holds-in) a [context](glossary.md#context) holds in it too. No [relation](glossary.md#relation) both holds and does not hold in one context from one [thing](glossary.md#thing) to a thing. A context may leave the question open, so that neither holds in it.

*Example. The bedtime story never says whether Spot wears a collar. In the story he neither wears one nor goes without one.*

<a id="line-19.1"></a>**19.1** *Definition.* A [statement](glossary.md#statement) that [claims](glossary.md#claim) something in a [context](glossary.md#context) ([4.03](#line-4.03)) is **[made within](glossary.md#made-within)** that context. A statement made within no context is made **[outright](glossary.md#outright)**. [Things](glossary.md#thing) are so outright when they are so, whatever any context has.

<a id="line-19.11"></a>**19.11** *Theorem ([1.2](#line-1.2), [4.03](#line-4.03), [19.1](#line-19.1)).* A [statement](glossary.md#statement) [made within](glossary.md#made-within) a [context](glossary.md#context) is [true](glossary.md#true) exactly when [things](glossary.md#thing) are so in the context as it [claims](glossary.md#claim). It says nothing of whether they are so [outright](glossary.md#outright).

*Example. A [statement](glossary.md#statement) [made within](glossary.md#made-within) the bedtime story [claims](glossary.md#claim) that Spot talks. It is [true](glossary.md#true), and Spot does not talk.*

<a id="line-19.12"></a>**19.12** *Theorem ([4.03](#line-4.03), [9.01](#line-9.01), [19.1](#line-19.1)).* Two [statements](glossary.md#statement) [contradict](glossary.md#contradict) each other only when both are made [outright](glossary.md#outright) or both within one [context](glossary.md#context). A statement [made within](glossary.md#made-within) a context contradicts no statement made outright, and none made within another context.

*Example. "Spot talks", [made within](glossary.md#made-within) the bedtime story, and "Spot does not talk", made [outright](glossary.md#outright), do not [contradict](glossary.md#contradict) each other. Both are [true](glossary.md#true).*

<a id="line-19.2"></a>**19.2** *Definition.* An **[edge in a context](glossary.md#edge-in-a-context)** is a [claim](glossary.md#claim) that a named [relation](glossary.md#relation) [holds in](glossary.md#holds-in) the [context](glossary.md#context) from one [node](glossary.md#node) to a node. The **[graph of](glossary.md#graph-of-a-context)** a context is the [graph](glossary.md#graph) ([4.3](#line-4.3)) whose nodes are the nodes of a [tapestry](glossary.md#tapestry), and whose [edges](glossary.md#edge) are the edges in the context that the [statements](glossary.md#statement) of the tapestry claim or [entail](glossary.md#entails), together with the tapestry's [initiation](glossary.md#initiation) edges ([5.1](#line-5.1)) and [kind-of](glossary.md#kind-of) edges ([16.0](#line-16.0)), each taken in the context. The edges of the tapestry itself ([4.32](#line-4.32)) are the edges claimed [outright](glossary.md#outright).

<a id="line-19.21"></a>**19.21** *Axiom.* What the lines from 4.05 to the end of section 18 say of a [tapestry](glossary.md#tapestry)'s [edges](glossary.md#edge), and of the [nodes](glossary.md#node) those edges [place](glossary.md#places), holds of the [graph](glossary.md#graph) of any one [context](glossary.md#context), with each [claim](glossary.md#claim) taken in the context. What they say of nodes, [authors](glossary.md#author), [records](glossary.md#record) and [moments](glossary.md#moment) of making does not change: a [statement](glossary.md#statement) [made within](glossary.md#made-within) a context is still made by its author, at its [moment of making](glossary.md#moment-of-making), in the [content](glossary.md#content) of a node [on record](glossary.md#on-record).

*Example. Talking dog is a [concept](glossary.md#concept), and [outright](glossary.md#outright) its [extension](glossary.md#extension) is empty ([3.22](#line-3.22)). A [class thread](glossary.md#class-thread) [made within](glossary.md#made-within) the bedtime story [places](glossary.md#places) Spot in its extension in the story. Outright no class thread places him there, and he is no [instance](glossary.md#instance) of it.*

<a id="line-19.22"></a>**19.22** *Theorem ([19.2](#line-19.2)).* The [graph](glossary.md#graph) of every [context](glossary.md#context) has the [nodes](glossary.md#node) of the [tapestry](glossary.md#tapestry). A node used within one context is the same node within every other, and [outright](glossary.md#outright).

*Example. Bo believes that Ann's shop opens on Sundays. It does not. One [node](glossary.md#node) [stands for](glossary.md#stands-for) the shop. That it opens on Sundays [holds in](glossary.md#holds-in) Bo's belief and not [outright](glossary.md#outright).*

<a id="line-19.23"></a>**19.23** *Theorem ([9.03](#line-9.03), [9.12](#line-9.12), [19.01](#line-19.01), [19.11](#line-19.11), [19.21](#line-19.21)).* [Statements](glossary.md#statement) [made within](glossary.md#made-within) one [context](glossary.md#context) cannot all be [true](glossary.md#true) when their [claims](glossary.md#claim) [entail](glossary.md#entails) that a [relation](glossary.md#relation) both holds and does not [hold in](glossary.md#holds-in) it, since 19.01 [rules](glossary.md#rule) that out. They then [conflict](glossary.md#conflict) ([9.03](#line-9.03)), and an [observer](glossary.md#observer) [accepts](glossary.md#accepts) no statements that conflict ([9.12](#line-9.12)). Two [sources](glossary.md#source) that disagree about what holds in one story conflict, as two that disagree about what is so [outright](glossary.md#outright) do.

<a id="line-19.24"></a>**19.24** *Theorem ([16.01](#line-16.01), [19.2](#line-19.2), [19.21](#line-19.21)).* Where a [kind-of](glossary.md#kind-of) [edge](glossary.md#edge) from M to N is [true](glossary.md#true), the [propagation](glossary.md#propagation) edge from the [superset](glossary.md#superset) of N to the superset of M is true in every [context](glossary.md#context). The kind-of edge is in the [graph](glossary.md#graph) of every context ([19.2](#line-19.2)). Within each, its truth [entails](glossary.md#entails) the propagation edge's ([16.01](#line-16.01)).

*Example. Irish setter is [a kind of](glossary.md#a-kind-of) dog. In the bedtime story too, everything that is an Irish setter is a dog.*

<a id="line-19.25"></a>**19.25** *Observation.* A [propagation](glossary.md#propagation) [edge](glossary.md#edge) with no [kind-of](glossary.md#kind-of) edge beside it may be [true](glossary.md#true) [outright](glossary.md#outright) and [false](glossary.md#false) in a [context](glossary.md#context).

*Case. Every dog at the shelter is vaccinated, so the [set](glossary.md#set) of all vaccinated animals [includes](glossary.md#includes) the set of all shelter dogs. No [kind-of](glossary.md#kind-of) [edge](glossary.md#edge) runs between the two [concepts](glossary.md#concept) ([6.23](#line-6.23)). In a story, a dog arrives at the shelter that no one has vaccinated. In that story, the edge is [false](glossary.md#false).*

<a id="line-19.3"></a>**19.3** *Theorem ([1.3](#line-1.3), [4.41](#line-4.41), [9.0](#line-9.0), [19.0](#line-19.0)).* A [context](glossary.md#context) is a [thing](glossary.md#thing), so a [node](glossary.md#node) may [stand for](glossary.md#stands-for) it, and [statements](glossary.md#statement) made [outright](glossary.md#outright) may say who made a plan, when a story was told, or whose a belief is.

<a id="line-19.31"></a>**19.31** *Observation.* A [context](glossary.md#context) may be one that another context has.

*Case. In the bedtime story the cat believes that Spot is asleep, and Spot is awake. The story gives the cat a belief, which is a [context](glossary.md#context) of its own. Spot's being asleep [holds in](glossary.md#holds-in) the cat's belief, and does not hold in the story.*

<a id="line-19.4"></a>**19.4** *Theorem ([12.0](#line-12.0), [12.01](#line-12.01), [19.11](#line-19.11), [19.21](#line-19.21)).* Know-how [stated](glossary.md#states) within a [context](glossary.md#context) is what [holds in](glossary.md#holds-in) that context. A [prescription](glossary.md#prescription) [edge](glossary.md#edge) in a story [claims](glossary.md#claim) what the story has its [things](glossary.md#thing) [call for](glossary.md#calls-for). It claims nothing of what they call for [outright](glossary.md#outright), and nothing of what whoever told the story judges they call for ([12.01](#line-12.01)).

*Example. In the bedtime story, a shoe left on the floor [calls for](glossary.md#calls-for) hiding it under the bed. [Outright](glossary.md#outright) it calls for no such [thing](glossary.md#thing).*

<a id="line-19.5"></a>**19.5** *Observation.* A [statement](glossary.md#statement) [made within](glossary.md#made-within) a plan can be settled before the [moments](glossary.md#moment) it is about.

*Case. On Monday Ann makes a plan that has Spot walked at six on Friday. On Monday a [statement](glossary.md#statement) [made within](glossary.md#made-within) the plan, that Spot is walked at six on Friday, is [true](glossary.md#true) already, since the plan has it so ([19.11](#line-19.11)). Whether Spot is walked at six on Friday, [outright](glossary.md#outright), is settled on Friday.*

<a id="line-19.6"></a>**19.6** *Theorem ([4.03](#line-4.03), [4.05](#line-4.05), [4.5](#line-4.5), [19.0](#line-19.0), [19.1](#line-19.1)).* What a [source](glossary.md#source) supposes for an example can be [stated](glossary.md#states) within a supposition. Such [statements](glossary.md#statement) [claim](glossary.md#claim) nothing [outright](glossary.md#outright), so they [place](glossary.md#places) nothing outright, and a [tapestry](glossary.md#tapestry)'s [extensions](glossary.md#extension) are the same with them as without them.

*Example. A note says: say a dog called Rex chews a shoe. Within that supposition Rex is a dog and chews a shoe. [Outright](glossary.md#outright), Rex's [node](glossary.md#node) can be an [instance](glossary.md#instance) of a [concept](glossary.md#concept) such as supposed [thing](glossary.md#thing), so that it is no [orphan](glossary.md#orphan) ([8.21](#line-8.21)), and no [class thread](glossary.md#class-thread) made outright [places](glossary.md#places) it in dog's [extension](glossary.md#extension).*

## 20. Branches and calendars

<a id="line-20"></a>**20** Branches of one course of events are [contexts](glossary.md#context) on one [timeline](glossary.md#timeline); a [calendar](glossary.md#calendar) divides a timeline into [units](glossary.md#unit), by which [periods](glossary.md#period) are counted; and a [frame](glossary.md#frame) may have more than one [period slot](glossary.md#period-slot).

This section adds terms and changes none of the counts in section 10. It amends the theorem 14.21.

<a id="line-20.0"></a>**20.0** *Observation.* Two branches of one course of events can be two [contexts](glossary.md#context) on one [timeline](glossary.md#timeline).

*Case. Ann's plan for Saturday has two branches: the museum if it rains, and the park if it does not. Each branch is a supposition the plan has ([19.31](#line-19.31)). The museum visit [holds in](glossary.md#holds-in) the first and not in the second. Both visits are on the [calendar](glossary.md#calendar)'s [timeline](glossary.md#timeline), on the same Saturday.*

<a id="line-20.1"></a>**20.1** *Definition.* A **[calendar](glossary.md#calendar)** on a [timeline](glossary.md#timeline) is a [set](glossary.md#set) of [periods](glossary.md#period) of the timeline, its **[units](glossary.md#unit)**, no two of which share a [moment](glossary.md#moment).

*Example. The days are a [calendar](glossary.md#calendar) on the [timeline](glossary.md#timeline) of 14.1's example, and so are the years. The year 2010 [includes](glossary.md#includes) 365 of the days and one of the years.*

<a id="line-20.11"></a>**20.11** *Theorem ([14.12](#line-14.12), [20.1](#line-20.1)).* Of two different [units](glossary.md#unit) of one [calendar](glossary.md#calendar), one [precedes](glossary.md#precedes) the other. Two [periods](glossary.md#period) of one [timeline](glossary.md#timeline) share a [moment](glossary.md#moment) or one precedes the other ([14.12](#line-14.12)), and two units share none.

<a id="line-20.2"></a>**20.2** *Definition.* A [period](glossary.md#period) is n **[units long](glossary.md#units-long)** in a [calendar](glossary.md#calendar) when it [includes](glossary.md#includes) ([2.4](#line-2.4)) exactly n of the calendar's [units](glossary.md#unit), and each of its [moments](glossary.md#moment) is an [element](glossary.md#element) of one of them. Some periods, no two of which share a moment, are n units long **[in all](glossary.md#in-all)** when their numbers of units, counted one period after another, come to n.

*Example. The [period](glossary.md#period) from the [start](glossary.md#start) of 2010 to the end of 2014 is five [units long](glossary.md#units-long) in the [calendar](glossary.md#calendar) of years: it is five years long. Ann worked at the bakery for that period and again from the start of 2020 to the end of 2024. Her years of service are ten years long [in all](glossary.md#in-all).*

<a id="line-20.21"></a>**20.21** *Definition.* In a [calendar](glossary.md#calendar), a [unit](glossary.md#unit) q is n **[units after](glossary.md#units-after)** a unit p when p [precedes](glossary.md#precedes) q and exactly n − 1 of the calendar's units are preceded by p and precede q. Then p is n **[units before](glossary.md#units-before)** q.

*Example. In the [calendar](glossary.md#calendar) of years, 2015 is five [units after](glossary.md#units-after) 2010.*

<a id="line-20.22"></a>**20.22** *Observation.* Two [sources](glossary.md#source) can disagree about how the [units](glossary.md#unit) of two [calendars](glossary.md#calendar) line up, and then their [statements](glossary.md#statement) [conflict](glossary.md#conflict).

*Case. A diary numbers the days of a holiday from day 1. One note says that day 1 is 3 August, and another that it is 4 August. A [same-as](glossary.md#same-as) [edge](glossary.md#edge) ([17.0](#line-17.0)) [runs from](glossary.md#runs-from) the day 1 [node](glossary.md#node) to each date's node. By 17.01 the two dates would then be one [period](glossary.md#period). With the [statement](glossary.md#statement) that 3 August [precedes](glossary.md#precedes) 4 August, which [reads through](glossary.md#reads-through) nodes ([17.11](#line-17.11)), that would make a period precede itself, which no period does ([14.01](#line-14.01), [14.1](#line-14.1)). So the statements [conflict](glossary.md#conflict) ([9.03](#line-9.03)).*

<a id="line-20.3"></a>**20.3** *Observation.* A [frame](glossary.md#frame) may have more than one [period slot](glossary.md#period-slot).

*Case. Sending a parcel is a [frame](glossary.md#frame) whose [slots](glossary.md#slots) are the sender, the parcel, the one it is sent to, when it is sent and when it arrives. The last two are [period slots](glossary.md#period-slot). A parcel sent in May and delivered in June [fills](glossary.md#fill) both, and the frame relates its [values](glossary.md#value) during no one [period](glossary.md#period).*

## 10. What is chosen, not deduced

The system rests on 14 primitives and 35 axioms, and a [tapestry](glossary.md#tapestry) is [well-formed](glossary.md#well-formed) when it [fulfils](glossary.md#fulfils) 9 [requirements](glossary.md#requirement). Everything else is a definition, a convention, or is [entailed](glossary.md#entails).

### The primitives

[Thing](glossary.md#thing) ([1.0](#line-1.0)), [relation](glossary.md#relation) ([1.1](#line-1.1)), [sentence](glossary.md#sentence) ([1.2](#line-1.2)), [standing for](glossary.md#stands-for) ([1.4](#line-1.4)), [set](glossary.md#set) ([2.0](#line-2.0)), [concept](glossary.md#concept) ([3.0](#line-3.0)), [judgement](glossary.md#judgement) ([3.001](#line-3.001)), [procedure](glossary.md#procedure) ([3.002](#line-3.002)), [condition](glossary.md#condition) ([3.02](#line-3.02)), [statement](glossary.md#statement) ([4.0](#line-4.0)), [record](glossary.md#record) ([4.06](#line-4.06)), [calling for](glossary.md#calls-for) ([12.0](#line-12.0)), [moment](glossary.md#moment), [timeline](glossary.md#timeline) and [earlier than](glossary.md#earlier-than) ([14.0](#line-14.0)), and [context](glossary.md#context) and [holding in](glossary.md#holds-in) ([19.0](#line-19.0)).

### The axioms

| Group | Axioms | Where they come from |
| --- | --- | --- |
| [Things](glossary.md#thing), [relations](glossary.md#relation) and [sets](glossary.md#set) | 1.11, 1.3, 1.41, 2.1, 2.3, 2.32 | Ordinary logic and set theory |
| [Concepts](glossary.md#concept) | 3.01, 3.11, 3.12 | The logic of [intension](glossary.md#intension) and [extension](glossary.md#extension). 3.01 is added to leave room for [observers](glossary.md#observer) |
| [Statements](glossary.md#statement) and [nodes](glossary.md#node) | 4.01, 4.02, 4.03, 4.11, 4.33, 4.4 | This treatise. 4.02 follows the fifth [claim](glossary.md#claim) of the team's model. Section 18 widened the middle clause of 4.4, so that a [concept](glossary.md#concept) may [admit](glossary.md#admits) [things](glossary.md#thing) off the [record](glossary.md#record). Section 19 widened 4.03, so that a statement may claim what [holds in](glossary.md#holds-in) a [context](glossary.md#context) |
| [Stated](glossary.md#states) [membership](glossary.md#membership), [implicit](glossary.md#implicit) [edges](glossary.md#edge), [copies](glossary.md#copy) | 4.23, 4.5, 4.61, 5.43 | Tapestry's normalization document and its account of duality |
| Well-formedness is not compulsory | 8.01 | The normalization document, on intended violations |
| [Observers](glossary.md#observer) and trust | 9.0, 9.12, 9.13, 9.21, 9.22, 9.32, 9.4 | The five [claims](glossary.md#claim) of the team's model. 9.12 is added here |
| Know-how | 12.01, 12.03 | This treatise. 12.03 is the old principle that what should be done can be done, taken for everything one [thing](glossary.md#thing) [calls for](glossary.md#calls-for) at once |
| Time | 14.01, 14.02, 14.3 | The order of time. 14.3 is added here |
| Kinds | 16.2 | This treatise |
| [Contexts](glossary.md#context) | 19.01, 19.21 | This treatise |

### What the axioms serve

The problem at the head of this treatise has three parts. People have to agree on what a word means and which [things](glossary.md#thing) fall under it. No one among them is in charge. And the means have to be few.

The axioms of sections 1 and 2 come from ordinary logic and [set](glossary.md#set) theory, and 3.11 and 3.12 from any account of [concepts](glossary.md#concept). They serve no part of the problem in particular. The rest are Tapestry's own.

| Axiom | Serves | How |
| --- | --- | --- |
| 3.01 | No one in charge | Whether a [thing](glossary.md#thing) [satisfies](glossary.md#satisfies) a [concept](glossary.md#concept) is left to each [observer](glossary.md#observer), so no answer is given for all of them |
| 4.01, 4.11 | No one in charge | With no authority to vouch for a [statement](glossary.md#statement), an [observer](glossary.md#observer) weighs it by who made it ([9.2](#line-9.2)). So each statement and each [node](glossary.md#node) has one [author](glossary.md#author) |
| 4.02 | No one in charge | If making a [statement](glossary.md#statement) made it [true](glossary.md#true), whoever spoke would decide |
| 4.03 | Agreement | People who disagree have to be able to say so. A [statement](glossary.md#statement) may deny as well as affirm, and may say what a story, a plan or a belief has so without claiming it |
| 4.23 | None directly | It keeps the [record](glossary.md#record) small. An [edge](glossary.md#edge) gets a [node](glossary.md#node) of its own only when the edge itself is to be judged |
| 4.33 | None directly | It makes a [tapestry](glossary.md#tapestry) something that can be gone through to the end. The [loops](glossary.md#loop) of section 8 rest on it ([8.3](#line-8.3), [8.34](#line-8.34)) |
| 4.4 | Agreement | Every [set](glossary.md#set) in a [tapestry](glossary.md#tapestry) is a set of [nodes](glossary.md#node) [on record](glossary.md#on-record), so two [observers](glossary.md#observer) can compare their [extensions](glossary.md#extension) ([9.51](#line-9.51)) |
| 4.5 | No one in charge | A [procedure](glossary.md#procedure) that worked out from a [node](glossary.md#node)'s [content](glossary.md#content) whether it is a dog would settle the question for everyone. [Membership](glossary.md#membership) is left to [statements](glossary.md#statement), which each [observer](glossary.md#observer) [accepts](glossary.md#accepts) or not |
| 4.61 | None directly | Each [edge](glossary.md#edge) is decided once. A [copy](glossary.md#copy) that has fallen out of date is remade and settles nothing |
| 5.43 | Few means | One form [places](glossary.md#places) a [node](glossary.md#node). Every [observer](glossary.md#observer) reads every [author](glossary.md#author)'s placing the same way, and there is one form to take up |
| 8.01 | No one in charge | To keep a malformed [statement](glossary.md#statement) out, someone would have to be the one who refuses it. Failures are reported, and each [observer](glossary.md#observer) deals with them |
| 9.0 | No one in charge | No one can stop a [statement](glossary.md#statement) being made |
| 9.12 | Agreement | A [view](glossary.md#view) that affirmed and denied one [thing](glossary.md#thing) would give no answer to agree with |
| 9.13 | No one in charge | [Accepting](glossary.md#accepts) is done by each [observer](glossary.md#observer) and holds for that observer alone |
| 9.21 | No one in charge | A [degree of trust](glossary.md#degree-of-trust) that someone assigned would make that someone the authority. It is worked out from what [authors](glossary.md#author) say of one another |
| 9.22 | No one in charge | A [view](glossary.md#view) rests on the [record](glossary.md#record) and on the [observer](glossary.md#observer)'s own trust, and on nothing else |
| 9.32 | No one in charge | No [observer](glossary.md#observer)'s [view](glossary.md#view) is the answer for the rest |
| 9.4 | Agreement | Two [authors](glossary.md#author) make two [nodes](glossary.md#node). For the two authors to agree, the nodes have to be able to [stand for](glossary.md#stands-for) one [concept](glossary.md#concept) |
| 12.01 | No one in charge | What a [thing](glossary.md#thing) [calls for](glossary.md#calls-for) is left to each [observer](glossary.md#observer), as [membership](glossary.md#membership) is ([3.01](#line-3.01)) |
| 12.03 | Agreement | Know-how that asked for acts that cannot all be done would give no answer to follow, or to agree with |
| 14.01, 14.02 | None directly | They make time a line, so that [periods](glossary.md#period) can be compared |
| 14.3 | Agreement | [Observers](glossary.md#observer) who compare their [views](glossary.md#view) need to know what was said by when |
| 16.2 | Few means | A genus [stated](glossary.md#states) as one [condition](glossary.md#condition) brings all of its conditions, so none need stating twice |
| 19.01 | Agreement | A [context](glossary.md#context) that had one [thing](glossary.md#thing) both so and not so would give nothing to agree on, and a [source](glossary.md#source) that disagreed with itself about a story could not be found out |
| 19.21 | Few means | What works [outright](glossary.md#outright) works in a [context](glossary.md#context), so stories, plans and beliefs need no means of their own |

An axiom that serves no part of the problem, and that no theorem rests on, is one the system could do without.

### The requirements

| [Requirement](glossary.md#requirement) | What it demands | Its number in Tapestry's normalization document |
| --- | --- | --- |
| 5.11 | One [initiation](glossary.md#initiation) [edge](glossary.md#edge), and so one [superset](glossary.md#superset), for each [concept node](glossary.md#concept-node) | 1 |
| 5.44 | A [class thread](glossary.md#class-thread) to every [node](glossary.md#node) that [statements](glossary.md#statement) [place](glossary.md#places) in a [concept](glossary.md#concept)'s [extension](glossary.md#extension) | None |
| 8.1 | One [address](glossary.md#address) for each [node](glossary.md#node) | 7 |
| 8.21 | No [orphans](glossary.md#orphan) | 3 |
| 8.24 | Every [superset](glossary.md#superset) an [instance](glossary.md#instance) of the [meta-concept](glossary.md#meta-concept) named "superset" | 5 |
| 8.25 | Every [concept node](glossary.md#concept-node) an [instance](glossary.md#instance) of the [meta-concept](glossary.md#meta-concept) named "[class thread](glossary.md#class-thread) header" | None |
| 8.4 | Every [node](glossary.md#node) that is [placed](glossary.md#places) in a [concept](glossary.md#concept)'s [extension](glossary.md#extension) [meets](glossary.md#meets) the [schema](glossary.md#schema) kept with the concept | 4 |
| 8.5 | At most one [schema node](glossary.md#schema-node) for each [concept node](glossary.md#concept-node) | 11 |
| 8.51 | [Short names](glossary.md#short-name) unique for each [author](glossary.md#author) | 10 |

### Results that are entailed, not assumed

- A [concept](glossary.md#concept) has no [elements](glossary.md#element) and no [subsets](glossary.md#subset), and "subset of a concept" is [meaningless](glossary.md#meaningless) ([3.26](#line-3.26), [3.34](#line-3.34)).
- Among [paths](glossary.md#path) of [class-thread edges](glossary.md#class-thread-edge), only a [class thread](glossary.md#class-thread) [places](glossary.md#places) a [node](glossary.md#node) in an [extension](glossary.md#extension) ([5.42](#line-5.42)).
- Every [instance](glossary.md#instance) of a [concept](glossary.md#concept) is [valid](glossary.md#valid) for it ([7.23](#line-7.23)). The normalization document demands this as its item 4. Here it follows once the [conditions](glossary.md#condition) of a [schema](glossary.md#schema) are counted among the concept's, and the [requirement](glossary.md#requirement) is kept for what is [stated](glossary.md#states) ([8.4](#line-8.4)).
- Where a [node](glossary.md#node) does not [meet](glossary.md#meets) a [schema](glossary.md#schema), the [schema-of](glossary.md#schema-of) [edge](glossary.md#edge) and the [statements](glossary.md#statement) that [place](glossary.md#places) the node are not all [true](glossary.md#true) ([7.25](#line-7.25)), and no [observer](glossary.md#observer) [accepts](glossary.md#accepts) them together ([9.35](#line-9.35)).
- The [requirement](glossary.md#requirement) against [orphans](glossary.md#orphan) [entails](glossary.md#entails) a [loop](glossary.md#loop) of [concept nodes](glossary.md#concept-node). The requirement that every concept node be an [instance](glossary.md#instance) of one [meta-concept](glossary.md#meta-concept) ([8.25](#line-8.25)) entails a loop of one [node](glossary.md#node), which Tapestry's documents call the "[class thread](glossary.md#class-thread) anomaly" ([8.3](#line-8.3), [8.31](#line-8.31)). The normalization document demands exactly one such loop, as its item 9. Here at least one is entailed, and nothing excludes more.
- The [superset](glossary.md#superset) of the [meta-concept](glossary.md#meta-concept) named "superset" is an [element](glossary.md#element) of the [set](glossary.md#set) it [stands for](glossary.md#stands-for) ([8.33](#line-8.33)). Tapestry's documents do not mention this.
- If every [edge](glossary.md#edge) were [explicit](glossary.md#explicit) there would be a [loop](glossary.md#loop) of [termination](glossary.md#termination) edges ([8.34](#line-8.34)). According to the documents the regress would never end. In a [finite](glossary.md#finite) [tapestry](glossary.md#tapestry) it ends in a loop.
- The [extension](glossary.md#extension) of a [concept](glossary.md#concept) is relative to a [view](glossary.md#view) ([9.31](#line-9.31)). No axiom [claims](glossary.md#claim) it directly.
- An [import](glossary.md#import), if [true](glossary.md#true), [entails](glossary.md#entails) inclusion in both directions ([9.42](#line-9.42)). The documents draw one.
- A [thing](glossary.md#thing) that [bars](glossary.md#bars) a [concept](glossary.md#concept) does not [call for](glossary.md#calls-for) it ([12.11](#line-12.11)), so [statements](glossary.md#statement) that ask for an act and bar it [conflict](glossary.md#conflict).
- [Suggesting](glossary.md#suggests) [places](glossary.md#places) nothing ([12.21](#line-12.21)). A sign [calls for](glossary.md#calls-for) considering a [concept](glossary.md#concept) and makes nothing its [instance](glossary.md#instance).

### Where the wording departs from Tapestry's documents

| Word | In the documents | Here |
| --- | --- | --- |
| [concept](glossary.md#concept) | Three meanings: the header [node](glossary.md#node), the [concept graph](glossary.md#concept-graph), the full concept | The [rule](glossary.md#rule) only. The others are "[concept node](glossary.md#concept-node)" and "concept graph" |
| [element](glossary.md#element) | Used of a [concept](glossary.md#concept): "an individual [instance](glossary.md#instance) of a concept". `CONCEPTS.md` treats "element" and "instance" as one word | Used of a [set](glossary.md#set) only. Of a concept, "instance" |
| [superset](glossary.md#superset) | Both a [node](glossary.md#node) and a [relation](glossary.md#relation) (`IS_A_SUPERSET_OF`). In `CONCEPTS.md`, the [set](glossary.md#set) itself: "the set of everything a [concept](glossary.md#concept) describes" | The node only. The set is the "[extension](glossary.md#extension)", and the relation is "[includes](glossary.md#includes)" |
| [set](glossary.md#set) | A [sort](glossary.md#sort) of [node](glossary.md#node) | The mathematical set. The node is a "[set node](glossary.md#set-node)" |
| list | A decentralized list: the nostr form of a [concept](glossary.md#concept), made of a header and its items | Not a term here. [Things](glossary.md#thing) collected without order are a [set](glossary.md#set) ([2.0](#line-2.0)), and things taken in order are a [sequence](glossary.md#sequence) ([1.24](#line-1.24)). The word is left to the document for the nostr implementation |
| [property](glossary.md#property), [schema](glossary.md#schema) | One [name](glossary.md#name) for the [node](glossary.md#node) and for what it [stands for](glossary.md#stands-for) | "Property" and "[property node](glossary.md#property-node)", "schema" and "[schema node](glossary.md#schema-node)" |
| [rule](glossary.md#rule) | A numbered item of the normalization document | "[Requirement](glossary.md#requirement)". "Rule" is kept for a [concept](glossary.md#concept) |
| [implicit](glossary.md#implicit), [explicit](glossary.md#explicit) | Said of relationships | Said of [edges](glossary.md#edge), in the same sense |
| [tapestry](glossary.md#tapestry) | In the glossary, a [graph](glossary.md#graph) that passes normalization. In the Bible and the graph-operations notes, one chosen collection of [integrated](glossary.md#integrated) [concepts](glossary.md#concept) | The graph drawn from one [record](glossary.md#record) ([4.32](#line-4.32)). The stricter sense is "[well-formed](glossary.md#well-formed)" |
| [concept graph](glossary.md#concept-graph) | In the glossary, one [concept](glossary.md#concept)'s. In the Bible and the graph-operations notes, also the whole [graph](glossary.md#graph) of one installation | One [concept node](glossary.md#concept-node)'s only ([5.5](#line-5.5)) |
| integration [by element](glossary.md#by-element) | In `CONCEPTS.md` the example is a plain [element](glossary.md#element): Spot in Irish setters | A [termination](glossary.md#termination) [edge](glossary.md#edge) that integrates two [concept nodes](glossary.md#concept-node) ([6.12](#line-6.12)) |

### Choices made where the documents are silent

1. An [edge](glossary.md#edge) is a [claim](glossary.md#claim) and not a [statement](glossary.md#statement), so an [implicit](glossary.md#implicit) edge needs no [author](glossary.md#author) of its own ([4.2](#line-4.2), [4.22](#line-4.22)).
2. Every [node](glossary.md#node) has one [author](glossary.md#author), and its [content](glossary.md#content) is that author's [statements](glossary.md#statement) ([4.11](#line-4.11)). The documents assume it without [stating](glossary.md#states) it.
3. A [statement](glossary.md#statement) may deny as well as affirm ([4.03](#line-4.03)), and no [view](glossary.md#view) has statements that [conflict](glossary.md#conflict) ([9.12](#line-9.12)). Conflict covers more than two statements that [contradict](glossary.md#contradict) each other ([9.03](#line-9.03)).
4. Trust is a degree and not a [relation](glossary.md#relation) that holds or fails ([9.2](#line-9.2)). It is settled together with acceptance ([9.23](#line-9.23)).
5. Acceptance may depend on every [statement](glossary.md#statement) of the [tapestry](glossary.md#tapestry), and not on the [author](glossary.md#author) of one statement alone ([9.22](#line-9.22)).
6. An [observer](glossary.md#observer) [adopts](glossary.md#adopts) one [concept node](glossary.md#concept-node) among those judged to [stand for](glossary.md#stands-for) one [concept](glossary.md#concept) ([9.5](#line-9.5)).
7. [Subsumption](glossary.md#subsumes) is defined by [sets](glossary.md#set) of [conditions](glossary.md#condition) ([3.3](#line-3.3)), and not by entailment, which is more general and harder to follow. A [tapestry](glossary.md#tapestry) [states](glossary.md#states) it only by a [kind-of](glossary.md#kind-of) [edge](glossary.md#edge) ([16.0](#line-16.0)), and a [propagation](glossary.md#propagation) edge [claims](glossary.md#claim) less ([5.61](#line-5.61)).
8. The [conditions](glossary.md#condition) of a [schema](glossary.md#schema) are among its [concept](glossary.md#concept)'s conditions ([7.21](#line-7.21)), so every [instance](glossary.md#instance) is [valid](glossary.md#valid) ([7.23](#line-7.23)). Meeting the schema still makes no [node](glossary.md#node) an instance: [membership](glossary.md#membership) is [stated](glossary.md#states) ([4.5](#line-4.5)).
9. Words are told apart by their letters in order, and not by what they mean. So one [lexicon entry](glossary.md#lexicon-entry) may be an entry for two [concept nodes](glossary.md#concept-node) ([11.02](#line-11.02)), and an [instance](glossary.md#instance) of two [parts of speech](glossary.md#part-of-speech) ([11.33](#line-11.33)).
10. [Calling for](glossary.md#calls-for) is a primitive ([12.0](#line-12.0)), so what should be done is never [computed](glossary.md#computed) from what is ([12.02](#line-12.02)). [Statements](glossary.md#statement) [unless excepted](glossary.md#unless-excepted) give way only to [narrower](glossary.md#narrower) [concepts](glossary.md#concept) ([12.41](#line-12.41)). Two that [meet](glossary.md#meets) at one [thing](glossary.md#thing), neither narrower than the other, [conflict](glossary.md#conflict) until a statement about a concept narrower than both settles it ([12.43](#line-12.43)).
11. A [relation](glossary.md#relation) has two [places](glossary.md#places) ([1.1](#line-1.1)), and three or more [things](glossary.md#thing) are related by a [frame](glossary.md#frame), whose [instances](glossary.md#instance) [fill](glossary.md#fill) its [slots](glossary.md#slots) ([13.5](#line-13.5)).
12. Time is a line of [moments](glossary.md#moment) on each [timeline](glossary.md#timeline) ([14.0](#line-14.0), [14.02](#line-14.02)). [Edges](glossary.md#edge) and [membership](glossary.md#membership) say nothing of when ([14.21](#line-14.21)), and what holds for a while is an [instance](glossary.md#instance) of a [frame](glossary.md#frame) with a [period slot](glossary.md#period-slot) ([14.2](#line-14.2)).
13. [Conditions](glossary.md#condition) can be [on record](glossary.md#on-record) ([15.0](#line-15.0)). A [statement](glossary.md#statement) that a [concept](glossary.md#concept)'s conditions are [complete](glossary.md#complete) ([15.2](#line-15.2)) lets an [observer](glossary.md#observer) judge [membership](glossary.md#membership) from them and read [subsumption](glossary.md#subsumes) ([15.21](#line-15.21), [15.22](#line-15.22)). Membership is still [stated](glossary.md#states) ([15.23](#line-15.23)).
14. A [concept](glossary.md#concept) that asks for [satisfying](glossary.md#satisfies) another asks for all that the other asks ([16.2](#line-16.2)), so a genus [stated](glossary.md#states) as a [condition](glossary.md#condition) makes the concept [a kind of](glossary.md#a-kind-of) it.
15. Two [nodes](glossary.md#node) may be [stated](glossary.md#states) to [stand for](glossary.md#stands-for) one [thing](glossary.md#thing) by a [same-as](glossary.md#same-as) [edge](glossary.md#edge) ([17.0](#line-17.0)). It [places](glossary.md#places) nothing ([17.2](#line-17.2)), and only [relations](glossary.md#relation) that [read through](glossary.md#reads-through) nodes pass across it ([17.11](#line-17.11)).
16. A [condition](glossary.md#condition) may ask for a [relation](glossary.md#relation) to some [thing](glossary.md#thing) that [satisfies](glossary.md#satisfies) a [concept](glossary.md#concept), on the [record](glossary.md#record) or off it ([18.0](#line-18.0), [4.4](#line-4.4)), and a relation may [read through](glossary.md#reads-through) [nodes](glossary.md#node) at one end only ([18.1](#line-18.1)).
17. A [statement](glossary.md#statement) may [claim](glossary.md#claim) what [holds in](glossary.md#holds-in) a [context](glossary.md#context), and then claims nothing [outright](glossary.md#outright) ([4.03](#line-4.03), [19.1](#line-19.1)). Within one context the lines hold as they do outright, on the same [nodes](glossary.md#node) ([19.21](#line-19.21), [19.22](#line-19.22)), and statements of different contexts do not [contradict](glossary.md#contradict) each other ([19.12](#line-19.12)). A [concept](glossary.md#concept)'s [superset](glossary.md#superset) and its kinds are the same in every context ([19.2](#line-19.2), [19.24](#line-19.24)).
18. Branches of one course of events are [contexts](glossary.md#context) on one [timeline](glossary.md#timeline), not timelines that branch ([20.0](#line-20.0)). Time is counted in a [calendar](glossary.md#calendar)'s [units](glossary.md#unit) ([20.1](#line-20.1), [20.2](#line-20.2)).

### What is left open

1. [Subsumption](glossary.md#subsumes) has an [edge](glossary.md#edge), the [kind-of](glossary.md#kind-of) edge ([16.0](#line-16.0)). An [observer](glossary.md#observer) who [accepts](glossary.md#accepts) one accepts the [class threads](glossary.md#class-thread) its truth [entails](glossary.md#entails) ([16.1](#line-16.1)), and 5.44 asks that they be [stated](glossary.md#states). An [import](glossary.md#import) ([9.41](#line-9.41)) also entails inclusion; item 2 covers it.
2. An [observer](glossary.md#observer) who [accepts](glossary.md#accepts) an [import](glossary.md#import) takes the [class threads](glossary.md#class-thread) of both [nodes](glossary.md#node) to reach the same nodes ([17.3](#line-17.3)), so both inclusions of 9.42 are meant, and 5.44 asks that both be [stated](glossary.md#states). Tapestry's documents draw one. Import and [supersession](glossary.md#supersession) are described in the normalization document only: no wire format is specified for either, and the reference implementation has neither.
3. Nothing requires vertical and horizontal [edges](glossary.md#edge) to agree. "Spot is an [instance](glossary.md#instance) of Irish setter" and "Spot's [value](glossary.md#value) for breed is the Irish setter [node](glossary.md#node)" can be [stated](glossary.md#states) independently.
4. A [concept node](glossary.md#concept-node)'s [schema](glossary.md#schema) may differ [as of](glossary.md#as-of) two [moments](glossary.md#moment) ([14.33](#line-14.33)). Whether the [node](glossary.md#node) has then come to [stand for](glossary.md#stands-for) another [concept](glossary.md#concept) ([3.11](#line-3.11)), or one of the schemas was wrong or left a [condition](glossary.md#condition) out, is a [judgement](glossary.md#judgement). The text does not say which.
5. The [method](glossary.md#method) ([9.21](#line-9.21) to [9.23](#line-9.23)) lies outside the treatise. So does the way an [observer](glossary.md#observer) comes to [accept](glossary.md#accepts) only some of a group of [statements](glossary.md#statement) that [conflict](glossary.md#conflict) ([9.03](#line-9.03)): where a [placed](glossary.md#places) [node](glossary.md#node) does not [meet](glossary.md#meets) a [schema](glossary.md#schema), whether the [class thread](glossary.md#class-thread) or the [schema-of](glossary.md#schema-of) [edge](glossary.md#edge) is given up ([9.35](#line-9.35)).
6. Tags are not treated. A tagging is a [statement](glossary.md#statement) by an [author](glossary.md#author) about a [node](glossary.md#node). Whether it is a [termination](glossary.md#termination) [edge](glossary.md#edge) or an edge of a [type](glossary.md#type) of its own is not settled here.
7. The documents [name](glossary.md#name) a third way of integrating [concepts](glossary.md#concept), by shared [properties](glossary.md#property). It is not treated.
8. The documents have two further [types](glossary.md#type) of [edge](glossary.md#edge) between [nodes](glossary.md#node) of different [authors](glossary.md#author): one node deferring to another's definition, and one node made from another. Both are further along than [import](glossary.md#import) and [supersession](glossary.md#supersession): the first has a draft specification, and the second is built. Neither is treated.
9. The documents conjecture that, in a [well-formed](glossary.md#well-formed) [tapestry](glossary.md#tapestry), the [edges](glossary.md#edge) and the [copies](glossary.md#copy) determine each other completely. It is unproved, and only 4.61 is used here.
10. What a [node](glossary.md#node) [stands for](glossary.md#stands-for) outside the [record](glossary.md#record) ([4.41](#line-4.41)) is not treated, beyond whether two nodes stand for one [thing](glossary.md#thing) ([17.0](#line-17.0)).
11. No wire format is given. How [statements](glossary.md#statement) become signed events is for the protocol specifications.
12. Tapestry's documents make a [node](glossary.md#node) a [concept node](glossary.md#concept-node) by its [place](glossary.md#places) in the [graph](glossary.md#graph): it is the [source](glossary.md#source) of an [initiation](glossary.md#initiation) [edge](glossary.md#edge). Here, that a node [stands for](glossary.md#stands-for) a [concept](glossary.md#concept) is taken as given ([4.13](#line-4.13)), and 5.11 then requires the edge.
13. In Tapestry's data, a [value](glossary.md#value) for an enumerated [property](glossary.md#property) is the [name](glossary.md#name) of a [node](glossary.md#node). Here the value is the node itself ([7.32](#line-7.32)).
14. Tapestry's normalization document has four more numbered items that are not [requirements](glossary.md#requirement) here. Items 2 and 6 are about wire data, item 8 is what 9.4 to 9.5 treat, and 8.31 departs from item 9. A new rulebook is being drafted in the graph-operations notes, and section 8 is to be checked against it once it settles.
15. Which [concepts](glossary.md#concept) are [parts of speech](glossary.md#part-of-speech) is not settled. This section gives four: noun, verb, adjective and adverb ([11.3](#line-11.3)). Words such as "the", "she", "of" and "and" fit none of the four, and English grammar gives them parts of speech of their own.
16. Nothing here requires one entry for each word. Two [authors](glossary.md#author) may make entries that [stand for](glossary.md#stands-for) one word, as they may make [concept nodes](glossary.md#concept-node) that stand for one [concept](glossary.md#concept) ([9.4](#line-9.4)). How a [lexicon](glossary.md#lexicon) treats two such entries is not settled.
17. [Subject](glossary.md#subject) and [object](glossary.md#object) are defined for [statements](glossary.md#statement) ([13.2](#line-13.2)), not for [sentences](glossary.md#sentence). Which word of a sentence [names](glossary.md#name) a statement's subject is a matter of grammar, which is not treated.
18. A word here is its letters in order, so "eat", "eats" and "ate" are three words, each with an entry of its own, and a [lexicon](glossary.md#lexicon) of base words does not [suffice for](glossary.md#suffices-for) "Spot eats". Grammar [joins](glossary.md#joins) them as forms of one word. That [relation](glossary.md#relation) is not treated. Nor is whether a capital is the same letter as its small form, which decides whether "Work" and "work" are one word.
19. Steps in order are acts whose [periods](glossary.md#period) immediately [precede](glossary.md#precedes) one another ([14.11](#line-14.11)). A [relation](glossary.md#relation) saying of two [concepts](glossary.md#concept) of acts that one is followed by the other is not defined here.
20. Goals: what an act is for, and which goal comes first when two compete. Priority between two [concepts](glossary.md#concept) that [meet](glossary.md#meets) ([12.43](#line-12.43)) is left to them.
21. Whether a [statement](glossary.md#statement) [unless excepted](glossary.md#unless-excepted) is read in the [view](glossary.md#view) of whoever [accepts](glossary.md#accepts) it. Its [claim](glossary.md#claim) stays the same, but the exceptions are the view's, so which [things](glossary.md#thing) it reaches changes from view to view ([12.41](#line-12.41)).
22. A [relation](glossary.md#relation) from a [thing](glossary.md#thing) to a [concept](glossary.md#concept), as in "Spot chases cats", holds to the concept. A relation to some thing that [satisfies](glossary.md#satisfies) a concept is what an [existential](glossary.md#existential) [condition](glossary.md#condition) asks for ([18.0](#line-18.0)). Beyond that, what it says of things off the [record](glossary.md#record) is part of item 10.
23. A [condition node](glossary.md#condition-node)'s [content](glossary.md#content) [names](glossary.md#name) its [relation node](glossary.md#relation-node) and second [node](glossary.md#node), or [states](glossary.md#states) its [condition](glossary.md#condition) in words ([15.0](#line-15.0), [15.1](#line-15.1)). How it does so is for the wire formats (item 11).
24. Whether an [edge](glossary.md#edge)'s [type](glossary.md#type) must [name](glossary.md#name) a [relation node](glossary.md#relation-node) ([13.0](#line-13.0)), as the [graph](glossary.md#graph) [rule](glossary.md#rule) `relationship-type-allowed` requires of the owner's and admins' writes, is for the check of item 14.
25. A [record](glossary.md#record) keeps the [moment of making](glossary.md#moment-of-making) that a [statement](glossary.md#statement)'s [author](glossary.md#author) [states](glossary.md#states), which may be [false](glossary.md#false) ([4.02](#line-4.02)). How a wire format records it, and whether an [observer](glossary.md#observer) trusts it, is for item 11.
26. A [statement](glossary.md#statement) [made within](glossary.md#made-within) a plan is settled when the plan is made ([19.5](#line-19.5)). Statements made [outright](glossary.md#outright) about [moments](glossary.md#moment) that have not come yet, such as a forecast's, are [true](glossary.md#true) or [false](glossary.md#false) as any are ([1.2](#line-1.2)), but nothing [on record](glossary.md#on-record) can settle them before those moments. How a [view](glossary.md#view) treats such a statement until then is not settled.
27. An [observer](glossary.md#observer)'s [view](glossary.md#view) [as of](glossary.md#as-of) a [moment](glossary.md#moment) ([14.31](#line-14.31)) is judged now. What the observer [accepted](glossary.md#accepts) at that moment is [on record](glossary.md#on-record) only where they [stated](glossary.md#states) it, as a stated [degree of trust](glossary.md#degree-of-trust) is ([9.24](#line-9.24)).
28. A [concept](glossary.md#concept) known from its cases rather than its [conditions](glossary.md#condition), whose [instances](glossary.md#instance) share no one list of conditions, as Wittgenstein said of games, can have no [true](glossary.md#true) [statement](glossary.md#statement) that its conditions are [complete](glossary.md#complete) ([15.2](#line-15.2)). How a [tapestry](glossary.md#tapestry) [states](glossary.md#states) such a concept beyond its instances is not settled.
29. Whether an [observer](glossary.md#observer) who [accepts](glossary.md#accepts) that two [nodes](glossary.md#node) [stand for](glossary.md#stands-for) one [thing](glossary.md#thing) must [place](glossary.md#places) both in the same [concepts](glossary.md#concept) ([17.2](#line-17.2)), and from which of them the observer reads the thing, as adoption does for [concept nodes](glossary.md#concept-node) ([9.5](#line-9.5)), is not settled. Merging two nodes into one is an operation on the [record](glossary.md#record), which this treatise does not treat.
30. Whether anything else that holds [outright](glossary.md#outright) also [holds in](glossary.md#holds-in) a [context](glossary.md#context) that says nothing of it, as a town's country holds in a story [set](glossary.md#set) there, is not settled. A [concept](glossary.md#concept)'s [superset](glossary.md#superset) and its kinds are the same in every context ([19.2](#line-19.2), [19.24](#line-19.24)), and a [propagation](glossary.md#propagation) [edge](glossary.md#edge) with no [kind-of](glossary.md#kind-of) edge beside it need not be ([19.25](#line-19.25)). 19.01 carries into a context only what holds there already, and what that [entails](glossary.md#entails).
31. A belief here holds whatever it [entails](glossary.md#entails) and nothing that [conflicts](glossary.md#conflict) ([19.01](#line-19.01)). People believe less than that, and sometimes believe [things](glossary.md#thing) that conflict. How a [tapestry](glossary.md#tapestry) [states](glossary.md#states) such beliefs is not settled.
32. A [context](glossary.md#context) that changes, as a story being revised or a plan remade, may be one context whose [statements](glossary.md#statement) replace one another, or one context for each version. Which is not settled.
33. How sure a [source](glossary.md#source) is, as in "perhaps" or "most likely", is not treated. Each of two alternatives can be [stated](glossary.md#states) within a supposition of its own ([19.6](#line-19.6)), and nothing here weighs them.
34. How a [statement](glossary.md#statement) is marked as [made within](glossary.md#made-within) a [context](glossary.md#context), and how a context is named, is for the wire formats (item 11).
35. Lengths that are not a whole number of [units](glossary.md#unit), such as half a day or about three weeks, are not treated. Nor is whether a [calendar](glossary.md#calendar)'s units are all one length. In the calendar of months, February and July are each one unit.
36. A [moment](glossary.md#moment) or [period](glossary.md#period) known only roughly, as in "the early 1990s", is not treated, beyond its lying in a period that is known.
37. A [value](glossary.md#value) can be [computed](glossary.md#computed) from others, as an age is from a date of birth and a [moment](glossary.md#moment), or a year from another year and a number of years after it. [Stated](glossary.md#states) on its own, it goes stale when what it was computed from changes. How a [tapestry](glossary.md#tapestry) states what a value is computed from is not treated.

## The strict verbs

Each [relation](glossary.md#relation) [joins](glossary.md#joins) two [sorts](glossary.md#sort) of [thing](glossary.md#thing) and has one verb ([1.32](#line-1.32)). A [sentence](glossary.md#sentence) that uses a verb between sorts its relation does not join is [meaningless](glossary.md#meaningless) ([1.33](#line-1.33)). Sorts overlap, so a thing may come under more than one row: a [concept](glossary.md#concept) is also a thing.

| Between | Verb | Defined at | [Type](glossary.md#type) of [edge](glossary.md#edge) that [claims](glossary.md#claim) it |
| --- | --- | --- | --- |
| a [thing](glossary.md#thing) and a thing | [stands for](glossary.md#stands-for) | 1.4 | None |
| a [sentence](glossary.md#sentence) and a sentence | [entails](glossary.md#entails) | 1.21 | None |
| a [thing](glossary.md#thing) and a [set](glossary.md#set) | is an [element](glossary.md#element) of | 2.0 | [Termination](glossary.md#termination), `HAS_ELEMENT` |
| a [set](glossary.md#set) and a set | is a [subset](glossary.md#subset) of (from the other side: [includes](glossary.md#includes)) | 2.4 | [Propagation](glossary.md#propagation), `IS_A_SUPERSET_OF` |
| a [thing](glossary.md#thing) and a [concept](glossary.md#concept) | [satisfies](glossary.md#satisfies) (from the other side: [admits](glossary.md#admits); by way of the [extension](glossary.md#extension): is an [instance](glossary.md#instance) of) | 3.0, 3.27 | A whole [class thread](glossary.md#class-thread) |
| a [concept](glossary.md#concept) and a [set](glossary.md#set) | has as its [intension](glossary.md#intension) | 3.1 | None |
| a [concept](glossary.md#concept) and a [set](glossary.md#set) | [has as its extension](glossary.md#has-as-its-extension) | 3.25 | [Initiation](glossary.md#initiation), `IS_THE_CONCEPT_FOR` |
| a [concept](glossary.md#concept) and a concept | [subsumes](glossary.md#subsumes) (from the other side: is [a kind of](glossary.md#a-kind-of)) | 3.3 | [Kind-of](glossary.md#kind-of), with no [name](glossary.md#name) in Tapestry yet |
| a [thing](glossary.md#thing) and a [condition](glossary.md#condition) | [meets](glossary.md#meets) | 3.02 | None |
| an [author](glossary.md#author) and a [statement](glossary.md#statement) | makes | 4.0 | None |
| an [observer](glossary.md#observer) and a [statement](glossary.md#statement) | [accepts](glossary.md#accepts) | 4.04 | None |
| a [property](glossary.md#property) and a [concept](glossary.md#concept) | is a property of | 7.0 | [Property-of](glossary.md#property-of), `IS_A_PROPERTY_OF` |
| a [set](glossary.md#set) and a [relation](glossary.md#relation) | is the [range](glossary.md#range) of | 7.1 | [Enumeration](glossary.md#enumeration), `ENUMERATES` (to a [property node](glossary.md#property-node)); [range-of](glossary.md#range-of) (to any other [relation node](glossary.md#relation-node)), with no [name](glossary.md#name) in Tapestry yet |
| a [set](glossary.md#set) and a [relation](glossary.md#relation) | is the [domain](glossary.md#domain) of | 13.3 | [Domain-of](glossary.md#domain-of), with no [name](glossary.md#name) in Tapestry yet |
| a [relation](glossary.md#relation) and a relation | is the [inverse](glossary.md#inverse) of | 13.1 | [Inverse-of](glossary.md#inverse-of), with no [name](glossary.md#name) in Tapestry yet |
| a [thing](glossary.md#thing) and a [statement](glossary.md#statement) | is the [subject](glossary.md#subject) of; is the [object](glossary.md#object) of | 13.2 | None |
| a [moment](glossary.md#moment) and a moment | is [earlier than](glossary.md#earlier-than) (from the other side: is [later than](glossary.md#later-than)) | 14.0, 14.04 | None |
| a [period](glossary.md#period) and a period | [precedes](glossary.md#precedes) | 14.11 | None of its own |
| an [instance](glossary.md#instance) of a [frame](glossary.md#frame) and a [period](glossary.md#period) | [spans](glossary.md#spans) | 14.2 | A [period slot](glossary.md#period-slot) |
| a [statement](glossary.md#statement) and a [moment](glossary.md#moment) | is made at | 14.3 | None |
| a [statement](glossary.md#statement) and a [context](glossary.md#context) | is [made within](glossary.md#made-within) | 19.1 | None |
| a [condition](glossary.md#condition) and a [concept](glossary.md#concept) | is in the [intension](glossary.md#intension) of | 3.1, 15.0 | [Condition-of](glossary.md#condition-of), with no [name](glossary.md#name) in Tapestry yet |
| a [node](glossary.md#node) and a node | [stands for](glossary.md#stands-for) the same [thing](glossary.md#thing) as | 17.0 | [Same-as](glossary.md#same-as), with no [name](glossary.md#name) in Tapestry yet |
| a [node](glossary.md#node) and a [concept](glossary.md#concept) | is [valid](glossary.md#valid) for | 7.22 | None |
| a [tapestry](glossary.md#tapestry) and a [requirement](glossary.md#requirement) | [fulfils](glossary.md#fulfils) | 8.0 | None |
| an [observer](glossary.md#observer) and a [concept node](glossary.md#concept-node) | [adopts](glossary.md#adopts) | 9.5 | None |
| a [lexicon entry](glossary.md#lexicon-entry) and a [node](glossary.md#node) | [is an entry for](glossary.md#is-an-entry-for) | 11.01 | None |
| a [lexicon](glossary.md#lexicon) and a [sentence](glossary.md#sentence) | [suffices for](glossary.md#suffices-for) | 11.2 | None |
| a [thing](glossary.md#thing) and a [concept](glossary.md#concept) | [calls for](glossary.md#calls-for) | 12.0 | None |
| a [thing](glossary.md#thing) and a [concept](glossary.md#concept) | [bars](glossary.md#bars) | 12.1 | None |
| a [thing](glossary.md#thing) and a [concept](glossary.md#concept) | [suggests](glossary.md#suggests) | 12.2 | None |
| a [concept](glossary.md#concept) and a concept | [prescribes](glossary.md#prescribes) | 12.3 | [Prescription](glossary.md#prescription), with no [name](glossary.md#name) in Tapestry yet |
| a [concept](glossary.md#concept) and a concept | [forbids](glossary.md#forbids) | 12.3 | [Prohibition](glossary.md#prohibition), with no [name](glossary.md#name) in Tapestry yet |
| a [concept](glossary.md#concept) and a concept | [points to](glossary.md#points-to) | 12.3 | [Suggestion](glossary.md#suggestion), with no [name](glossary.md#name) in Tapestry yet |
| a [concept node](glossary.md#concept-node) and a concept node | [stands for](glossary.md#stands-for) the same [concept](glossary.md#concept) as; is to be [adopted](glossary.md#adopts) instead of | 9.41, 9.43 | [Import](glossary.md#import), `IMPORT`; [supersession](glossary.md#supersession), `SUPERCEDES` |

Ten [things](glossary.md#thing) defined above are not in the table, because each involves more than two things. [Statements](glossary.md#statement) [place](glossary.md#places) a thing in a [set](glossary.md#set) ([4.05](#line-4.05)). An [instance](glossary.md#instance) has a [value](glossary.md#value) for a [property](glossary.md#property) ([7.0](#line-7.0)). An [observer](glossary.md#observer) has a [degree of trust](glossary.md#degree-of-trust) in an [author](glossary.md#author) ([9.2](#line-9.2)). In a [view](glossary.md#view), one [concept](glossary.md#concept) is [narrower](glossary.md#narrower) than another ([12.4](#line-12.4)), and a concept [prescribes](glossary.md#prescribes), [forbids](glossary.md#forbids) or [points to](glossary.md#points-to) a concept [unless excepted](glossary.md#unless-excepted) ([12.41](#line-12.41)). Things [fill](glossary.md#fill) a [frame](glossary.md#frame) ([13.5](#line-13.5)). Among some [periods](glossary.md#period), one [immediately precedes](glossary.md#immediately-precedes) another ([14.11](#line-14.11)). A [relation](glossary.md#relation) [holds in](glossary.md#holds-in) a [context](glossary.md#context) from one thing to a thing ([19.0](#line-19.0)). A period is a number of [units long](glossary.md#units-long) in a [calendar](glossary.md#calendar), alone or with others [in all](glossary.md#in-all) ([20.2](#line-20.2)), and one [unit](glossary.md#unit) is a number of [units after](glossary.md#units-after) another ([20.21](#line-20.21)).

## Documents drawn on

All were read on 10 November 2026, and each is in a public repository. The tapestry-cli documents were last changed in March 2026. Where they differ from the Bible, the Bible is the newer.

- `CONCEPTS.md` in NosFabrica/protocols, branch main, last updated 2 November 2026: "The model in five claims" and "The concept graph's vocabulary".
- `docs/NORMALIZATION.md` in nous-clawds4/tapestry-cli, branch main: the class thread, its eleven numbered items, implicit and explicit relationships, and intended violations.
- `docs/glossary/` in nous-clawds4/tapestry-cli, branch main: class thread, concept, concept header, superset, set, element, property, tapestry, loose consensus and duality.
- `BIBLE.md` in TapestryProtocol/tapestry, branch staging: section 6, the concept graph data model, and section 23, class thread relationships.
- `protocols/drafts/inherit-from.md` in TapestryProtocol/tapestry, branch staging: where import and supersession stand among the relationships between authors.
- `docs/GRAPH_OPERATIONS_DESIGN_HANDOFF.md` in TapestryProtocol/tapestry, branch staging, 7 November 2026: the rulebook being drafted, and the current use of "Tapestry" and "concept graph".
- `tapestry-theory/toc.md` in wds4/tapestry-protocol, branch main: the eighteen headings of the Tapestry Theory.
