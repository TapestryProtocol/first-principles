# Glossary

> The terms of [Tapestry from First Principles](treatise-linked.md), in alphabetical order. Each entry repeats, word for word, the line of the treatise that introduces the term, and links to that line. The page is generated from [treatise.md](treatise.md) by `scripts/build.py`. To change an entry, edit the line in treatise.md and run the script.

174 terms. [A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [J](#j) · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w)

## <a id="a"></a>A

### <a id="a-kind-of"></a>a kind of

**3.3** *Definition.* [Concept](#concept) C **[subsumes](#subsumes)** concept D when the [intension](#intension) of C is a [subset](#subset) of the intension of D: every [condition](#condition) of C is also a condition of D. D is then **[a kind of](#a-kind-of)** C.

[Line 3.3 in the treatise](treatise-linked.md#line-3.3)

### <a id="accepts"></a>accepts

**4.04** *Definition.* An [observer](#observer) **[accepts](#accepts)** a [statement](#statement) by judging that it is [true](#true).

[Line 4.04 in the treatise](treatise-linked.md#line-4.04)

### <a id="address"></a>address

**4.1** *Definition.* A **[node](#node)** is a [thing](#thing) [on record](#on-record) that has an **[address](#address)**: a [name](#name) ([1.42](treatise-linked.md#line-1.42)) by which the [record](#record) finds it.

[Line 4.1 in the treatise](treatise-linked.md#line-4.1)

### <a id="admits"></a>admits

**3.0** *Primitive.* A **[concept](#concept)** is a **[rule](#rule)** of admission: something a [thing](#thing) either **[satisfies](#satisfies)** or does not. "Concept" and "rule" are two [names](#name) for one [sort](#sort) of thing. A rule **[admits](#admits)** what satisfies it.

[Line 3.0 in the treatise](treatise-linked.md#line-3.0)

### <a id="adopts"></a>adopts

**9.5** *Definition.* Among the [concept nodes](#concept-node) that an [observer](#observer) judges to [stand for](#stands-for) one [concept](#concept), the observer **[adopts](#adopts)** one: the [node](#node) from whose [superset](#superset) the observer takes the [extension](#extension), and from whose [schema node](#schema-node) the [schema](#schema).

[Line 9.5 in the treatise](treatise-linked.md#line-9.5)

### <a id="allowed-value"></a>allowed value

**7.1** *Definition.* The **[range](#range)** of a [relation](#relation) is a [set](#set) to which everything the relation holds to must belong. A [property](#property)'s [values](#value) are what it holds to ([7.0](treatise-linked.md#line-7.0)), and an [element](#element) of a property's range is an **[allowed value](#allowed-value)**.

[Line 7.1 in the treatise](treatise-linked.md#line-7.1)

### <a id="as-of"></a>as of

**14.31** *Definition.* A [record](#record) **[as of](#as-of)** a [moment](#moment) is the [set](#set) of the [statements](#statement) on it whose [moment of making](#moment-of-making) is not [later than](#later-than) that moment. An [observer](#observer)'s [view](#view) as of a moment is the set of the statements of the view that are in the record as of that moment.

[Line 14.31 in the treatise](treatise-linked.md#line-14.31)

### <a id="author"></a>author

**4.0** *Primitive.* A **[statement](#statement)** is a [sentence](#sentence) that someone has made, by saying it or by writing it down. Whoever made it is its **[author](#author)**. To **[state](#states)** something is to make a statement that [claims](#claim) it.

[Line 4.0 in the treatise](treatise-linked.md#line-4.0)

## <a id="b"></a>B

### <a id="bars"></a>bars

**12.1** *Definition.* A [thing](#thing) **[bars](#bars)** a [concept](#concept) when it [calls for](#calls-for) refraining from every act that [satisfies](#satisfies) the concept.

[Line 12.1 in the treatise](treatise-linked.md#line-12.1)

### <a id="belongs-to"></a>belongs to

**6.0** *Definition.* A [node](#node) **[belongs to](#belongs-to)** a [concept node](#concept-node) when it lies in that node's [concept graph](#concept-graph) ([5.5](treatise-linked.md#line-5.5)), or is one of its [property nodes](#property-node) or its [schema node](#schema-node) ([7.01](treatise-linked.md#line-7.01), [7.21](treatise-linked.md#line-7.21)). Two concept nodes are **[integrated](#integrated)** when an [edge](#edge) [runs from](#runs-from) a node that belongs to one to a node that belongs to the other.

[Line 6.0 in the treatise](treatise-linked.md#line-6.0)

### <a id="by-element"></a>by element

**6.12** *Definition.* Integration **[by element](#by-element)** is by a [termination](#termination) [edge](#edge) from a [set node](#set-node) that [belongs to](#belongs-to) one [concept node](#concept-node) to a [node](#node) that belongs to the other. The plainest case is a [target](#target) that is itself a concept node.

[Line 6.12 in the treatise](treatise-linked.md#line-6.12)

### <a id="by-subset"></a>by subset

**6.11** *Definition.* Integration **[by subset](#by-subset)** is by a [propagation](#propagation) [edge](#edge) from a [set node](#set-node) that [belongs to](#belongs-to) one [concept node](#concept-node) to a set node that belongs to the other.

[Line 6.11 in the treatise](treatise-linked.md#line-6.11)

## <a id="c"></a>C

### <a id="calendar"></a>calendar

**20.1** *Definition.* A **[calendar](#calendar)** on a [timeline](#timeline) is a [set](#set) of [periods](#period) of the timeline, its **[units](#unit)**, no two of which share a [moment](#moment).

[Line 20.1 in the treatise](treatise-linked.md#line-20.1)

### <a id="calls-for"></a>calls for

**12.0** *Primitive.* A [thing](#thing) **[calls for](#calls-for)** a [concept](#concept) when an act that [satisfies](#satisfies) the concept should be done about the thing.

[Line 12.0 in the treatise](treatise-linked.md#line-12.0)

### <a id="chains"></a>chains

**1.22** *Definition.* A [relation](#relation) **[chains](#chains)** when, for any a, b and c, its holding from a to b and from b to c [entails](#entails) its holding from a to c.

[Line 1.22 in the treatise](treatise-linked.md#line-1.22)

### <a id="checkable"></a>checkable

**7.2** *Definition.* A [condition](#condition) is **[checkable](#checkable)** when whether a [node](#node) [meets](#meets) it is [computed](#computed) from the node's [content](#content) ([3.002](treatise-linked.md#line-3.002)). The answer is then the same for every [observer](#observer).

[Line 7.2 in the treatise](treatise-linked.md#line-7.2)

### <a id="claim"></a>claim

**1.2** *Primitive.* A **[sentence](#sentence)** is a string of words that puts something forward as so. The sentence **[claims](#claim)** what it puts forward, and what it claims is its **[claim](#claim)**. A sentence is **[true](#true)** when [things](#thing) are as it claims, and **[false](#false)** when they are not.

[Line 1.2 in the treatise](treatise-linked.md#line-1.2)

### <a id="class-thread"></a>class thread

**5.4** *Definition.* A **[class thread](#class-thread)** is a [path](#path) made of one [initiation](#initiation) [edge](#edge), then any number of [propagation](#propagation) edges, possibly none, then one [termination](#termination) edge.

[Line 5.4 in the treatise](treatise-linked.md#line-5.4)

### <a id="class-thread-edge"></a>class-thread edge

**5.0** *Definition.* A **[class-thread edge](#class-thread-edge)** is an [edge](#edge) of one of three [types](#type): [initiation](#initiation), [propagation](#propagation) or [termination](#termination).

[Line 5.0 in the treatise](treatise-linked.md#line-5.0)

### <a id="complete"></a>complete

**15.2** *Definition.* A [statement](#statement) that a [concept node](#concept-node)'s [conditions](#condition) are **[complete](#complete)** [claims](#claim) that its [concept](#concept) has no conditions but those that [condition-of](#condition-of) [edges](#edge) to the [node](#node) give.

[Line 15.2 in the treatise](treatise-linked.md#line-15.2)

### <a id="computed"></a>computed

**3.002** *Primitive.* A **[procedure](#procedure)** is a series of steps fixed beforehand. Whoever follows the steps on the same [thing](#thing) reaches the same result, and no step asks for a [judgement](#judgement). A result is **[computed](#computed)** when a procedure yields it.

[Line 3.002 in the treatise](treatise-linked.md#line-3.002)

### <a id="concept"></a>concept

**3.0** *Primitive.* A **[concept](#concept)** is a **[rule](#rule)** of admission: something a [thing](#thing) either **[satisfies](#satisfies)** or does not. "Concept" and "rule" are two [names](#name) for one [sort](#sort) of thing. A rule **[admits](#admits)** what satisfies it.

[Line 3.0 in the treatise](treatise-linked.md#line-3.0)

### <a id="concept-graph"></a>concept graph

**5.5** *Definition.* The **[concept graph](#concept-graph)** of a [concept node](#concept-node) is the [graph](#graph) made of every [node](#node) and every [edge](#edge) that [lies on](#lies-on) some [class thread](#class-thread) running from it.

[Line 5.5 in the treatise](treatise-linked.md#line-5.5)

### <a id="concept-node"></a>concept node

**4.13** *Definition.* A **[concept node](#concept-node)** is a [node](#node) that [stands for](#stands-for) a [concept](#concept). A **[set node](#set-node)** is a node that stands for a [set](#set). For short, **[the concept of](#the-concept-of-a-concept-node)** a concept node is the concept it stands for, and **[the set of](#the-set-of-a-set-node)** a set node is the set it stands for.

[Line 4.13 in the treatise](treatise-linked.md#line-4.13)

### <a id="condition"></a>condition

**3.02** *Primitive.* A **[condition](#condition)** is something asked of a [thing](#thing). A thing **[meets](#meets)** a condition or does not.

[Line 3.02 in the treatise](treatise-linked.md#line-3.02)

### <a id="condition-node"></a>condition node

**15.0** *Definition.* A **[condition node](#condition-node)** is a [node](#node) that [stands for](#stands-for) a [condition](#condition) ([3.02](treatise-linked.md#line-3.02)). For short, **[the condition of](#the-condition-of)** a condition node is the condition it stands for. A **[condition-of](#condition-of)** [edge](#edge) [runs from](#runs-from) a condition node to a [concept node](#concept-node). It [claims](#claim): the condition of the [source](#source) is in the [intension](#intension) of the [concept](#concept) of the [target](#target). Tapestry has no [name](#name) for the [type](#type) yet.

[Line 15.0 in the treatise](treatise-linked.md#line-15.0)

### <a id="condition-of"></a>condition-of

**15.0** *Definition.* A **[condition node](#condition-node)** is a [node](#node) that [stands for](#stands-for) a [condition](#condition) ([3.02](treatise-linked.md#line-3.02)). For short, **[the condition of](#the-condition-of)** a condition node is the condition it stands for. A **[condition-of](#condition-of)** [edge](#edge) [runs from](#runs-from) a condition node to a [concept node](#concept-node). It [claims](#claim): the condition of the [source](#source) is in the [intension](#intension) of the [concept](#concept) of the [target](#target). Tapestry has no [name](#name) for the [type](#type) yet.

[Line 15.0 in the treatise](treatise-linked.md#line-15.0)

### <a id="conflict"></a>conflict

**9.03** *Definition.* [Statements](#statement) **[conflict](#conflict)** when they cannot all be [true](#true): their [claims](#claim), taken together with what is [computed](#computed) from the [content](#content) of [nodes](#node) ([3.002](treatise-linked.md#line-3.002)), [entail](#entails) that a [relation](#relation) both holds and does not hold from one [thing](#thing) to another. Two statements that [contradict](#contradict) each other conflict. Three or more may conflict where no two of them contradict each other.

[Line 9.03 in the treatise](treatise-linked.md#line-9.03)

### <a id="content"></a>content

**4.11** *Axiom.* Every [node](#node) has exactly one [author](#author), who made it. The **[content](#content)** of a node is what is kept in it: [statements](#statement) by its author.

[Line 4.11 in the treatise](treatise-linked.md#line-4.11)

### <a id="context"></a>context

**19.0** *Primitive.* A **[context](#context)** is something that has [things](#thing) so, whether or not they are so: a story, a plan, a belief, a supposition. What a context has so **[holds in](#holds-in)** it.

[Line 19.0 in the treatise](treatise-linked.md#line-19.0)

### <a id="contradict"></a>contradict

**9.01** *Definition.* Two [statements](#statement) **[contradict](#contradict)** each other when one [claims](#claim) that a [relation](#relation) holds from a to b and the other claims that it does not ([4.03](treatise-linked.md#line-4.03)).

[Line 9.01 in the treatise](treatise-linked.md#line-9.01)

### <a id="copy"></a>copy

**4.6** *Definition.* A [node](#node) may keep in its [content](#content) [edges](#edge) that [statements](#statement) in other nodes already [entail](#entails). A [set node](#set-node) may keep its [elements](#element) in this way, and a [property node](#property-node) ([7.01](treatise-linked.md#line-7.01)) its [allowed values](#allowed-value). What is kept in this way is a **[copy](#copy)** of those edges.

[Line 4.6 in the treatise](treatise-linked.md#line-4.6)

## <a id="d"></a>D

### <a id="definite"></a>definite

**1.01** *Definition.* A question is **[definite](#definite)** when it has exactly one of two answers, yes or no.

[Line 1.01 in the treatise](treatise-linked.md#line-1.01)

### <a id="degree-of-trust"></a>degree of trust

**9.2** *Definition.* For each [observer](#observer) and each [author](#author) there is a **[degree of trust](#degree-of-trust)**: one position on a scale from none to full.

[Line 9.2 in the treatise](treatise-linked.md#line-9.2)

### <a id="domain"></a>domain

**13.3** *Definition.* The **[domain](#domain)** of a [relation](#relation) is a [set](#set) to which everything the relation holds from must belong. Its [range](#range) is the set of 7.1: a set to which everything it holds to must belong.

[Line 13.3 in the treatise](treatise-linked.md#line-13.3)

### <a id="domain-of"></a>domain-of

**13.31** *Definition.* A **[domain-of](#domain-of)** [edge](#edge) [runs from](#runs-from) a [set node](#set-node) to a [relation node](#relation-node). It [claims](#claim): the [set](#set) of the [source](#source) is the [domain](#domain) of the [relation](#relation) of the [target](#target). A **[range-of](#range-of)** edge runs from a set node to a relation node that is not a [property node](#property-node), and claims in the same way that the set of the source is the relation's [range](#range). A [property](#property)'s range is claimed by an [enumeration](#enumeration) edge ([7.3](treatise-linked.md#line-7.3)). Tapestry has no [names](#name) for these [types](#type) yet.

[Line 13.31 in the treatise](treatise-linked.md#line-13.31)

## <a id="e"></a>E

### <a id="earlier-than"></a>earlier than

**14.0** *Primitive.* A **[moment](#moment)** is a point in time, and a **[timeline](#timeline)** is a line of moments. Of two moments on one timeline, one may be **[earlier than](#earlier-than)** the other.

[Line 14.0 in the treatise](treatise-linked.md#line-14.0)

### <a id="edge"></a>edge

**4.2** *Definition.* An **[edge](#edge)** is a [claim](#claim) that a named [relation](#relation) ([1.42](treatise-linked.md#line-1.42)) holds from one [node](#node) to a node, which may be the same node or another ([1.1](treatise-linked.md#line-1.1)). The first node is its **[source](#source)** and the second its **[target](#target)**. The [name](#name) of the relation is its **[type](#type)**. An edge **[runs from](#runs-from)** its source to its target.

[Line 4.2 in the treatise](treatise-linked.md#line-4.2)

### <a id="edge-in-a-context"></a>edge in a context

**19.2** *Definition.* An **[edge in a context](#edge-in-a-context)** is a [claim](#claim) that a named [relation](#relation) [holds in](#holds-in) the [context](#context) from one [node](#node) to a node. The **[graph of](#graph-of-a-context)** a context is the [graph](#graph) ([4.3](treatise-linked.md#line-4.3)) whose nodes are the nodes of a [tapestry](#tapestry), and whose [edges](#edge) are the edges in the context that the [statements](#statement) of the tapestry claim or [entail](#entails), together with the tapestry's [initiation](#initiation) edges ([5.1](treatise-linked.md#line-5.1)) and [kind-of](#kind-of) edges ([16.0](treatise-linked.md#line-16.0)), each taken in the context. The edges of the tapestry itself ([4.32](treatise-linked.md#line-4.32)) are the edges claimed [outright](#outright).

[Line 19.2 in the treatise](treatise-linked.md#line-19.2)

### <a id="element"></a>element

**2.0** *Primitive.* A **[set](#set)** is a collection of [things](#thing), taken as one thing. The things collected are its **[elements](#element)**. **[Membership](#membership)** is the [relation](#relation) that holds from a thing to a set when the thing is an element of the set.

[Line 2.0 in the treatise](treatise-linked.md#line-2.0)

### <a id="empty-set"></a>empty set

**2.7** *Definition.* The **[empty set](#empty-set)** is the [set](#set) with no [elements](#element).

[Line 2.7 in the treatise](treatise-linked.md#line-2.7)

### <a id="entails"></a>entails

**1.21** *Definition.* One [sentence](#sentence) **[entails](#entails)** another when the second cannot be [false](#false) while the first is [true](#true). Several sentences entail another when it cannot be false while all of them are true. A line that "follows from" other lines is entailed by them.

[Line 1.21 in the treatise](treatise-linked.md#line-1.21)

### <a id="enumeration"></a>enumeration

**7.3** *Definition.* An **[enumeration](#enumeration)** [edge](#edge) [runs from](#runs-from) a [set node](#set-node) to a [property node](#property-node). It [claims](#claim): the [set](#set) of the [source](#source) is the [range](#range) of the [property](#property) the [target](#target) [stands for](#stands-for). Tapestry's [name](#name) for the [type](#type) is `ENUMERATES`.

[Line 7.3 in the treatise](treatise-linked.md#line-7.3)

### <a id="existential"></a>existential

**18.0** *Definition.* A [relational](#relational) [condition node](#condition-node) ([15.1](treatise-linked.md#line-15.1)) whose second [node](#node) is a [concept node](#concept-node) is **[existential](#existential)** when its [content](#content) says so. It then [stands for](#stands-for) the [condition](#condition) met by exactly the [things](#thing) from which the [relation](#relation) of its [relation node](#relation-node) holds to some thing that [satisfies](#satisfies) the [concept](#concept) of the second node.

[Line 18.0 in the treatise](treatise-linked.md#line-18.0)

### <a id="explicit"></a>explicit

**4.22** *Definition.* An [edge](#edge) is **[explicit](#explicit)** when the [content](#content) of some [node](#node) is a [statement](#statement) of that edge and nothing else. That node is given over to the edge. Otherwise the edge is **[implicit](#implicit)**: statements in the content of nodes [entail](#entails) it, and no node is given over to it.

[Line 4.22 in the treatise](treatise-linked.md#line-4.22)

### <a id="extension"></a>extension

**3.2** *Definition.* The **[extension](#extension)** of a [concept](#concept) over a [set](#set) S is the set of those [elements](#element) of S that [satisfy](#satisfies) it.

[Line 3.2 in the treatise](treatise-linked.md#line-3.2)

## <a id="f"></a>F

### <a id="false"></a>false

**1.2** *Primitive.* A **[sentence](#sentence)** is a string of words that puts something forward as so. The sentence **[claims](#claim)** what it puts forward, and what it claims is its **[claim](#claim)**. A sentence is **[true](#true)** when [things](#thing) are as it claims, and **[false](#false)** when they are not.

[Line 1.2 in the treatise](treatise-linked.md#line-1.2)

### <a id="fill"></a>fill

**13.5** *Definition.* A **[frame](#frame)** is a [concept](#concept) whose [instances](#instance) each have exactly one [value](#value) for each of two or more of its [properties](#property) ([7.0](treatise-linked.md#line-7.0)), its **[slots](#slots)**. [Things](#thing) **[fill](#fill)** a frame when an instance of the frame has them as its values.

[Line 13.5 in the treatise](treatise-linked.md#line-13.5)

### <a id="finish"></a>finish

**14.1** *Definition.* A **[period](#period)** is a [set](#set) ([2.0](treatise-linked.md#line-2.0)) of [moments](#moment) of one [timeline](#timeline): those that are neither [earlier than](#earlier-than) one moment, the period's **[start](#start)**, nor [later than](#later-than) another, its **[finish](#finish)**, where the start is not later than the finish.

[Line 14.1 in the treatise](treatise-linked.md#line-14.1)

### <a id="finite"></a>finite

**4.33** *Axiom.* A [record](#record) keeps only as many [nodes](#node) as can be counted to an end. A [tapestry](#tapestry) is therefore **[finite](#finite)**: its nodes and its [edges](#edge) can each be counted to an end.

[Line 4.33 in the treatise](treatise-linked.md#line-4.33)

### <a id="forbids"></a>forbids

**12.3** *Definition.* A [concept](#concept) C **[prescribes](#prescribes)** a concept D when every [instance](#instance) of C [calls for](#calls-for) D. C **[forbids](#forbids)** D when every instance of C [bars](#bars) D, and C **[points to](#points-to)** D when every instance of C [suggests](#suggests) D.

[Line 12.3 in the treatise](treatise-linked.md#line-12.3)

### <a id="frame"></a>frame

**13.5** *Definition.* A **[frame](#frame)** is a [concept](#concept) whose [instances](#instance) each have exactly one [value](#value) for each of two or more of its [properties](#property) ([7.0](treatise-linked.md#line-7.0)), its **[slots](#slots)**. [Things](#thing) **[fill](#fill)** a frame when an instance of the frame has them as its values.

[Line 13.5 in the treatise](treatise-linked.md#line-13.5)

### <a id="fulfils"></a>fulfils

**8.0** *Definition.* A **[requirement](#requirement)** is what a line with that label demands of a [tapestry](#tapestry). A tapestry **[fulfils](#fulfils)** a requirement when what the requirement demands is [true](#true) of it. A tapestry is **[well-formed](#well-formed)** when it fulfils requirements 5.11, 5.44, 8.1, 8.21, 8.24, 8.25, 8.4, 8.5 and 8.51.

[Line 8.0 in the treatise](treatise-linked.md#line-8.0)

## <a id="g"></a>G

### <a id="graph"></a>graph

**4.3** *Definition.* A **[graph](#graph)** is a [set](#set) of [nodes](#node) together with a set of [edges](#edge) that [run from](#runs-from) nodes of that set to nodes of that set.

[Line 4.3 in the treatise](treatise-linked.md#line-4.3)

### <a id="graph-of-a-context"></a>graph of (a context)

**19.2** *Definition.* An **[edge in a context](#edge-in-a-context)** is a [claim](#claim) that a named [relation](#relation) [holds in](#holds-in) the [context](#context) from one [node](#node) to a node. The **[graph of](#graph-of-a-context)** a context is the [graph](#graph) ([4.3](treatise-linked.md#line-4.3)) whose nodes are the nodes of a [tapestry](#tapestry), and whose [edges](#edge) are the edges in the context that the [statements](#statement) of the tapestry claim or [entail](#entails), together with the tapestry's [initiation](#initiation) edges ([5.1](treatise-linked.md#line-5.1)) and [kind-of](#kind-of) edges ([16.0](treatise-linked.md#line-16.0)), each taken in the context. The edges of the tapestry itself ([4.32](treatise-linked.md#line-4.32)) are the edges claimed [outright](#outright).

[Line 19.2 in the treatise](treatise-linked.md#line-19.2)

## <a id="h"></a>H

### <a id="has-as-its-extension"></a>has as its extension

**3.25** *Definition.* A [concept](#concept) **[has as its extension](#has-as-its-extension)** the [set](#set) of 3.2. This and having an [intension](#intension) ([3.1](treatise-linked.md#line-3.1)) are the two [relations](#relation) in this treatise that [join](#joins) a concept to a set.

[Line 3.25 in the treatise](treatise-linked.md#line-3.25)

### <a id="holds-in"></a>holds in

**19.0** *Primitive.* A **[context](#context)** is something that has [things](#thing) so, whether or not they are so: a story, a plan, a belief, a supposition. What a context has so **[holds in](#holds-in)** it.

[Line 19.0 in the treatise](treatise-linked.md#line-19.0)

### <a id="horizontal-integration"></a>horizontal integration

**7.31** *Definition.* **[Horizontal integration](#horizontal-integration)** is integration by an [enumeration](#enumeration) [edge](#edge): its [source](#source) is a [set node](#set-node) that [belongs to](#belongs-to) one [concept node](#concept-node), and its [target](#target) is a [property node](#property-node) of the other.

[Line 7.31 in the treatise](treatise-linked.md#line-7.31)

## <a id="i"></a>I

### <a id="identity"></a>identity

**1.12** *Definition.* **[Identity](#identity)** is the [relation](#relation) that holds from each [thing](#thing) to itself and to nothing else.

[Line 1.12 in the treatise](treatise-linked.md#line-1.12)

### <a id="immediately-precedes"></a>immediately precedes

**14.11** *Definition.* A [period](#period) p **[precedes](#precedes)** a period q when the [finish](#finish) of p is [earlier than](#earlier-than) the [start](#start) of q. Among some periods, p **[immediately precedes](#immediately-precedes)** q when p precedes q and none of them is preceded by p and precedes q.

[Line 14.11 in the treatise](treatise-linked.md#line-14.11)

### <a id="implicit"></a>implicit

**4.22** *Definition.* An [edge](#edge) is **[explicit](#explicit)** when the [content](#content) of some [node](#node) is a [statement](#statement) of that edge and nothing else. That node is given over to the edge. Otherwise the edge is **[implicit](#implicit)**: statements in the content of nodes [entail](#entails) it, and no node is given over to it.

[Line 4.22 in the treatise](treatise-linked.md#line-4.22)

### <a id="import"></a>import

**9.41** *Definition.* An **[import](#import)** [edge](#edge) [runs from](#runs-from) one [author](#author)'s [concept node](#concept-node) to another author's. It [claims](#claim): the two [nodes](#node) [stand for](#stands-for) one [concept](#concept). Its author is the author of its [source](#source). Tapestry's [name](#name) for the [type](#type) is `IMPORT`.

[Line 9.41 in the treatise](treatise-linked.md#line-9.41)

### <a id="in-all"></a>in all

**20.2** *Definition.* A [period](#period) is n **[units long](#units-long)** in a [calendar](#calendar) when it [includes](#includes) ([2.4](treatise-linked.md#line-2.4)) exactly n of the calendar's [units](#unit), and each of its [moments](#moment) is an [element](#element) of one of them. Some periods, no two of which share a moment, are n units long **[in all](#in-all)** when their numbers of units, counted one period after another, come to n.

[Line 20.2 in the treatise](treatise-linked.md#line-20.2)

### <a id="includes"></a>includes

**2.4** *Definition.* S is a **[subset](#subset)** of T when every [element](#element) of S is an element of T. The same [relation](#relation) named from T's side: T **[includes](#includes)** S.

[Line 2.4 in the treatise](treatise-linked.md#line-2.4)

### <a id="initiation"></a>initiation

**5.1** *Definition.* An **[initiation](#initiation)** [edge](#edge) [runs from](#runs-from) a [concept node](#concept-node) to a [set node](#set-node). It [claims](#claim): the [set](#set) of the [target](#target) is the [extension](#extension) of the [concept](#concept) of the [source](#source). Tapestry's [name](#name) for the [type](#type) is `IS_THE_CONCEPT_FOR`.

[Line 5.1 in the treatise](treatise-linked.md#line-5.1)

### <a id="instance"></a>instance

**3.27** *Definition.* A [thing](#thing) is an **[instance](#instance)** of a [concept](#concept) when it is an [element](#element) of the concept's [extension](#extension). By 3.2 this is the [relation](#relation) of [satisfying](#satisfies), named from the side of the extension.

[Line 3.27 in the treatise](treatise-linked.md#line-3.27)

### <a id="integrated"></a>integrated

**6.0** *Definition.* A [node](#node) **[belongs to](#belongs-to)** a [concept node](#concept-node) when it lies in that node's [concept graph](#concept-graph) ([5.5](treatise-linked.md#line-5.5)), or is one of its [property nodes](#property-node) or its [schema node](#schema-node) ([7.01](treatise-linked.md#line-7.01), [7.21](treatise-linked.md#line-7.21)). Two concept nodes are **[integrated](#integrated)** when an [edge](#edge) [runs from](#runs-from) a node that belongs to one to a node that belongs to the other.

[Line 6.0 in the treatise](treatise-linked.md#line-6.0)

### <a id="intension"></a>intension

**3.1** *Definition.* The **[intension](#intension)** of a [concept](#concept) is the [set](#set) of its [conditions](#condition) ([3.02](treatise-linked.md#line-3.02)): what a [thing](#thing) must [meet](#meets) to be [admitted](#admits). To [satisfy](#satisfies) a concept is to meet every condition in its intension.

[Line 3.1 in the treatise](treatise-linked.md#line-3.1)

### <a id="inverse"></a>inverse

**13.1** *Definition.* The **[inverse](#inverse)** of a [relation](#relation) is the relation that holds from b to a exactly when the first holds from a to b.

[Line 13.1 in the treatise](treatise-linked.md#line-13.1)

### <a id="inverse-of"></a>inverse-of

**13.12** *Definition.* An **[inverse-of](#inverse-of)** [edge](#edge) [runs from](#runs-from) a [relation node](#relation-node) to a relation node. It [claims](#claim): the [relation](#relation) of the [target](#target) is the [inverse](#inverse) of the relation of the [source](#source). Tapestry has no [name](#name) for the [type](#type) yet.

[Line 13.12 in the treatise](treatise-linked.md#line-13.12)

### <a id="is-an-entry-for"></a>is an entry for

**11.01** *Definition.* A [lexicon entry](#lexicon-entry) **[is an entry for](#is-an-entry-for)** a [node](#node) when what the entry [stands for](#stands-for) is a [name](#name) ([1.42](treatise-linked.md#line-1.42)) of what the node stands for. For a [concept node](#concept-node), that is a name of its [concept](#concept) ([4.13](treatise-linked.md#line-4.13)).

[Line 11.01 in the treatise](treatise-linked.md#line-11.01)

## <a id="j"></a>J

### <a id="joins"></a>joins

**1.32** *Definition.* A [relation](#relation) **[joins](#joins)** two [sorts](#sort) of [thing](#thing) when it can hold only from a thing of the first sort to a thing of the second.

[Line 1.32 in the treatise](treatise-linked.md#line-1.32)

### <a id="judgement"></a>judgement

**3.001** *Primitive.* A **[judgement](#judgement)** is a decision that something is so. Whoever makes it is an **[observer](#observer)**.

[Line 3.001 in the treatise](treatise-linked.md#line-3.001)

## <a id="k"></a>K

### <a id="kind-of"></a>kind-of

**16.0** *Definition.* A **[kind-of](#kind-of)** [edge](#edge) [runs from](#runs-from) a [concept node](#concept-node) to a concept node. It [claims](#claim): the [concept](#concept) of the [source](#source) is [a kind of](#a-kind-of) the concept of the [target](#target) ([3.3](treatise-linked.md#line-3.3)). Tapestry has no [name](#name) for the [type](#type) yet.

[Line 16.0 in the treatise](treatise-linked.md#line-16.0)

## <a id="l"></a>L

### <a id="later-than"></a>later than

**14.04** *Definition.* **[Later than](#later-than)** is the [inverse](#inverse) ([13.1](treatise-linked.md#line-13.1)) of [earlier than](#earlier-than).

[Line 14.04 in the treatise](treatise-linked.md#line-14.04)

### <a id="lexicon"></a>lexicon

**11.1** *Definition.* A **[lexicon](#lexicon)** is a [set](#set) ([2.0](treatise-linked.md#line-2.0)) of [lexicon entries](#lexicon-entry).

[Line 11.1 in the treatise](treatise-linked.md#line-11.1)

### <a id="lexicon-entry"></a>lexicon entry

**11.0** *Definition.* A **[lexicon entry](#lexicon-entry)** is a [node](#node) ([4.1](treatise-linked.md#line-4.1)) that [stands for](#stands-for) ([1.4](treatise-linked.md#line-1.4)) a word, or for a [name](#name) of more than one word ([1.42](treatise-linked.md#line-1.42)).

[Line 11.0 in the treatise](treatise-linked.md#line-11.0)

### <a id="lies-on"></a>lies on

**4.31** *Definition.* A **[path](#path)** is a [sequence](#sequence) of [edges](#edge) in which the [target](#target) of each is the [source](#source) of the next. A path [runs from](#runs-from) the source of its first edge to the target of its last. An edge **[lies on](#lies-on)** a path when it is in the sequence. A [node](#node) lies on a path when it is the source or the target of such an edge.

[Line 4.31 in the treatise](treatise-linked.md#line-4.31)

### <a id="lift"></a>lift

**13.4** *Definition.* The **[lift](#lift)** of a [relation](#relation) holds from a [concept](#concept) C to a [thing](#thing) b when the relation holds from every [instance](#instance) of C to b.

[Line 13.4 in the treatise](treatise-linked.md#line-13.4)

### <a id="loop"></a>loop

**1.24** *Definition.* A **[sequence](#sequence)** under a [relation](#relation) is a number of [things](#thing) taken in order, in which the relation holds from each to the next. A **[loop](#loop)** is a sequence whose last thing is also its first.

[Line 1.24 in the treatise](treatise-linked.md#line-1.24)

### <a id="loose-consensus"></a>loose consensus

**9.51** *Definition.* **[Loose consensus](#loose-consensus)** on a [concept](#concept) is the case where [observers](#observer), each with a separate [view](#view), [adopt](#adopts) the same [concept node](#concept-node). It is closer the more [elements](#element) their [extensions](#extension) for that [node](#node) share. That it comes about is a hope and not a result: nothing in this treatise [entails](#entails) it.

[Line 9.51 in the treatise](treatise-linked.md#line-9.51)

## <a id="m"></a>M

### <a id="made-within"></a>made within

**19.1** *Definition.* A [statement](#statement) that [claims](#claim) something in a [context](#context) ([4.03](treatise-linked.md#line-4.03)) is **[made within](#made-within)** that context. A statement made within no context is made **[outright](#outright)**. [Things](#thing) are so outright when they are so, whatever any context has.

[Line 19.1 in the treatise](treatise-linked.md#line-19.1)

### <a id="meaningless"></a>meaningless

**1.33** *Definition.* A [sentence](#sentence) is **[meaningless](#meaningless)** when it uses the verb of a [relation](#relation) between [sorts](#sort) of [thing](#thing) that the relation does not [join](#joins). A meaningless sentence is neither [true](#true) nor [false](#false).

[Line 1.33 in the treatise](treatise-linked.md#line-1.33)

### <a id="meets"></a>meets

**3.02** *Primitive.* A **[condition](#condition)** is something asked of a [thing](#thing). A thing **[meets](#meets)** a condition or does not.

[Line 3.02 in the treatise](treatise-linked.md#line-3.02)

### <a id="membership"></a>membership

**2.0** *Primitive.* A **[set](#set)** is a collection of [things](#thing), taken as one thing. The things collected are its **[elements](#element)**. **[Membership](#membership)** is the [relation](#relation) that holds from a thing to a set when the thing is an element of the set.

[Line 2.0 in the treatise](treatise-linked.md#line-2.0)

### <a id="meta-concept"></a>meta-concept

**8.23** *Definition.* A **[meta-concept](#meta-concept)** is a [concept](#concept) whose [instances](#instance) are [nodes](#node) that a [tapestry](#tapestry)'s own structure is made of. Tapestry's documents [name](#name) nine. Five [admit](#admits) exactly the nodes of one [sort](#sort) of this treatise: "[class thread](#class-thread) header" admits the [concept nodes](#concept-node), "[superset](#superset)" the supersets ([5.12](treatise-linked.md#line-5.12)), "[set](#set)" the [set nodes](#set-node), "[property](#property)" the [property nodes](#property-node) and "JSON [schema](#schema)" the [schema nodes](#schema-node). A sixth, "relationship", admits the nodes given over to [explicit](#explicit) [edges](#edge) ([4.22](treatise-linked.md#line-4.22)). A seventh, "relationship type", admits the [relation nodes](#relation-node) ([13.0](treatise-linked.md#line-13.0)). The other two, "node type" and "list", admit nodes that this treatise does not treat.

[Line 8.23 in the treatise](treatise-linked.md#line-8.23)

### <a id="method"></a>method

**9.21** *Axiom.* [Degrees of trust](#degree-of-trust) are [computed](#computed) ([3.002](treatise-linked.md#line-3.002)). A [stated](#states) [procedure](#procedure), the **[method](#method)**, yields them from the [statements](#statement) that [authors](#author) make about one another. No one assigns them.

[Line 9.21 in the treatise](treatise-linked.md#line-9.21)

### <a id="moment"></a>moment

**14.0** *Primitive.* A **[moment](#moment)** is a point in time, and a **[timeline](#timeline)** is a line of moments. Of two moments on one timeline, one may be **[earlier than](#earlier-than)** the other.

[Line 14.0 in the treatise](treatise-linked.md#line-14.0)

### <a id="moment-of-making"></a>moment of making

**14.3** *Axiom.* Every [statement](#statement) is made at one [moment](#moment), its **[moment of making](#moment-of-making)**. The moments of making of the statements on one [record](#record) [lie on](#lies-on) one [timeline](#timeline).

[Line 14.3 in the treatise](treatise-linked.md#line-14.3)

## <a id="n"></a>N

### <a id="name"></a>name

**1.42** *Definition.* A **[name](#name)** is a word, or a string of words, that [stands for](#stands-for) a [thing](#thing) ([1.4](treatise-linked.md#line-1.4)). A thing with a name is named.

[Line 1.42 in the treatise](treatise-linked.md#line-1.42)

### <a id="narrower"></a>narrower

**12.4** *Definition.* In a [view](#view), a [concept](#concept) E is **[narrower](#narrower)** than a concept C when the [statements](#statement) of the view [entail](#entails) that every [instance](#instance) of E is an instance of C, and do not entail that every instance of C is an instance of E.

[Line 12.4 in the treatise](treatise-linked.md#line-12.4)

### <a id="node"></a>node

**4.1** *Definition.* A **[node](#node)** is a [thing](#thing) [on record](#on-record) that has an **[address](#address)**: a [name](#name) ([1.42](treatise-linked.md#line-1.42)) by which the [record](#record) finds it.

[Line 4.1 in the treatise](treatise-linked.md#line-4.1)

## <a id="o"></a>O

### <a id="object"></a>object

**13.2** *Definition.* In a [statement](#statement) that a [relation](#relation) holds, or does not hold, from a to b ([4.03](treatise-linked.md#line-4.03)), a is the statement's **[subject](#subject)** and b its **[object](#object)**.

[Line 13.2 in the treatise](treatise-linked.md#line-13.2)

### <a id="observer"></a>observer

**3.001** *Primitive.* A **[judgement](#judgement)** is a decision that something is so. Whoever makes it is an **[observer](#observer)**.

[Line 3.001 in the treatise](treatise-linked.md#line-3.001)

### <a id="of-a-tapestry"></a>of (a tapestry)

**4.32** *Definition.* A **[tapestry](#tapestry)** is the [graph](#graph) ([4.3](treatise-linked.md#line-4.3)) drawn from one [record](#record) ([4.06](treatise-linked.md#line-4.06)). Its [nodes](#node) are all the nodes on that record ([4.1](treatise-linked.md#line-4.1)). Its [edges](#edge) are all the edges that the [statements](#statement) made [outright](#outright) ([19.1](treatise-linked.md#line-19.1)) in the [content](#content) of those nodes [claim](#claim) or [entail](#entails) ([4.2](treatise-linked.md#line-4.2), [4.22](treatise-linked.md#line-4.22)). The statements **[of](#of-a-tapestry)** a tapestry are the statements in the content of its nodes ([4.11](treatise-linked.md#line-4.11)).

[Line 4.32 in the treatise](treatise-linked.md#line-4.32)

### <a id="on-record"></a>on record

**4.06** *Primitive.* A **[record](#record)** is a lasting store: what is put in one stays there and can be found again. A [thing](#thing) kept in one is **[on record](#on-record)**.

[Line 4.06 in the treatise](treatise-linked.md#line-4.06)

### <a id="orphan"></a>orphan

**8.2** *Definition.* An **[orphan](#orphan)** is a [node](#node) that is an [instance](#instance) of no [concept](#concept).

[Line 8.2 in the treatise](treatise-linked.md#line-8.2)

### <a id="outright"></a>outright

**19.1** *Definition.* A [statement](#statement) that [claims](#claim) something in a [context](#context) ([4.03](treatise-linked.md#line-4.03)) is **[made within](#made-within)** that context. A statement made within no context is made **[outright](#outright)**. [Things](#thing) are so outright when they are so, whatever any context has.

[Line 19.1 in the treatise](treatise-linked.md#line-19.1)

## <a id="p"></a>P

### <a id="part-of-speech"></a>part of speech

**11.3** *Definition.* A **[part of speech](#part-of-speech)** is a [concept](#concept) ([3.0](treatise-linked.md#line-3.0)) one of whose [conditions](#condition) ([3.02](treatise-linked.md#line-3.02)) is to be a [lexicon entry](#lexicon-entry). Its other conditions are about the positions in [sentences](#sentence) that the entry's word or [name](#name) can take.

[Line 11.3 in the treatise](treatise-linked.md#line-11.3)

### <a id="passes-through"></a>passes through

**1.23** *Definition.* A [relation](#relation) **[passes through](#passes-through)** a second relation when, for any a, b and c, the first holding from a to b and the second holding from b to c [entails](#entails) the first holding from a to c.

[Line 1.23 in the treatise](treatise-linked.md#line-1.23)

### <a id="path"></a>path

**4.31** *Definition.* A **[path](#path)** is a [sequence](#sequence) of [edges](#edge) in which the [target](#target) of each is the [source](#source) of the next. A path [runs from](#runs-from) the source of its first edge to the target of its last. An edge **[lies on](#lies-on)** a path when it is in the sequence. A [node](#node) lies on a path when it is the source or the target of such an edge.

[Line 4.31 in the treatise](treatise-linked.md#line-4.31)

### <a id="period"></a>period

**14.1** *Definition.* A **[period](#period)** is a [set](#set) ([2.0](treatise-linked.md#line-2.0)) of [moments](#moment) of one [timeline](#timeline): those that are neither [earlier than](#earlier-than) one moment, the period's **[start](#start)**, nor [later than](#later-than) another, its **[finish](#finish)**, where the start is not later than the finish.

[Line 14.1 in the treatise](treatise-linked.md#line-14.1)

### <a id="period-slot"></a>period slot

**14.2** *Definition.* A **[period slot](#period-slot)** is a [slot](#slots) ([13.5](treatise-linked.md#line-13.5)) whose [values](#value) are [periods](#period). An [instance](#instance) of a [frame](#frame) **[spans](#spans)** its value for a period slot.

[Line 14.2 in the treatise](treatise-linked.md#line-14.2)

### <a id="places"></a>places

**4.05** *Definition.* [Statements](#statement) **[place](#places)** a [thing](#thing) in a [set](#set) when their [claims](#claim), taken together, [entail](#entails) that the thing is an [element](#element) of that set.

[Line 4.05 in the treatise](treatise-linked.md#line-4.05)

### <a id="points-to"></a>points to

**12.3** *Definition.* A [concept](#concept) C **[prescribes](#prescribes)** a concept D when every [instance](#instance) of C [calls for](#calls-for) D. C **[forbids](#forbids)** D when every instance of C [bars](#bars) D, and C **[points to](#points-to)** D when every instance of C [suggests](#suggests) D.

[Line 12.3 in the treatise](treatise-linked.md#line-12.3)

### <a id="precedes"></a>precedes

**14.11** *Definition.* A [period](#period) p **[precedes](#precedes)** a period q when the [finish](#finish) of p is [earlier than](#earlier-than) the [start](#start) of q. Among some periods, p **[immediately precedes](#immediately-precedes)** q when p precedes q and none of them is preceded by p and precedes q.

[Line 14.11 in the treatise](treatise-linked.md#line-14.11)

### <a id="prescribes"></a>prescribes

**12.3** *Definition.* A [concept](#concept) C **[prescribes](#prescribes)** a concept D when every [instance](#instance) of C [calls for](#calls-for) D. C **[forbids](#forbids)** D when every instance of C [bars](#bars) D, and C **[points to](#points-to)** D when every instance of C [suggests](#suggests) D.

[Line 12.3 in the treatise](treatise-linked.md#line-12.3)

### <a id="prescription"></a>prescription

**12.5** *Definition.* A **[prescription](#prescription)** [edge](#edge) [runs from](#runs-from) a [concept node](#concept-node) to a concept node. It [claims](#claim): the [concept](#concept) of the [source](#source) [prescribes](#prescribes) the concept of the [target](#target). A **[prohibition](#prohibition)** edge claims that it [forbids](#forbids) it, and a **[suggestion](#suggestion)** edge that it [points to](#points-to) it. Each of the three [types](#type) has a second form, which claims the same [unless excepted](#unless-excepted). Tapestry has no [names](#name) for these types yet.

[Line 12.5 in the treatise](treatise-linked.md#line-12.5)

### <a id="procedure"></a>procedure

**3.002** *Primitive.* A **[procedure](#procedure)** is a series of steps fixed beforehand. Whoever follows the steps on the same [thing](#thing) reaches the same result, and no step asks for a [judgement](#judgement). A result is **[computed](#computed)** when a procedure yields it.

[Line 3.002 in the treatise](treatise-linked.md#line-3.002)

### <a id="prohibition"></a>prohibition

**12.5** *Definition.* A **[prescription](#prescription)** [edge](#edge) [runs from](#runs-from) a [concept node](#concept-node) to a concept node. It [claims](#claim): the [concept](#concept) of the [source](#source) [prescribes](#prescribes) the concept of the [target](#target). A **[prohibition](#prohibition)** edge claims that it [forbids](#forbids) it, and a **[suggestion](#suggestion)** edge that it [points to](#points-to) it. Each of the three [types](#type) has a second form, which claims the same [unless excepted](#unless-excepted). Tapestry has no [names](#name) for these types yet.

[Line 12.5 in the treatise](treatise-linked.md#line-12.5)

### <a id="propagation"></a>propagation

**5.2** *Definition.* A **[propagation](#propagation)** [edge](#edge) [runs from](#runs-from) a [set node](#set-node) to a set node. It [claims](#claim): the [set](#set) of the [source](#source) [includes](#includes) the set of the [target](#target). Tapestry's [name](#name) for the [type](#type) is `IS_A_SUPERSET_OF`, to be read as "includes".

[Line 5.2 in the treatise](treatise-linked.md#line-5.2)

### <a id="property"></a>property

**7.0** *Definition.* A **[property](#property)** of a [concept](#concept) is a named [relation](#relation) that holds from each [instance](#instance) of the concept to at most one [thing](#thing). That thing is the instance's **[value](#value)** for the property.

[Line 7.0 in the treatise](treatise-linked.md#line-7.0)

### <a id="property-node"></a>property node

**7.01** *Definition.* A **[property node](#property-node)** is a [node](#node) that [stands for](#stands-for) a [property](#property). A **[property-of](#property-of)** [edge](#edge) [runs from](#runs-from) a property node to a [concept node](#concept-node). It [claims](#claim): the property is a property of the [concept](#concept) of the [target](#target). The [source](#source) is then one of the target's property nodes. Tapestry's [name](#name) for the [type](#type) is `IS_A_PROPERTY_OF`. In Tapestry the edge does not reach the concept node in one step: it runs from a property node to the concept's primary property node, or, when the property is nested inside another, to that property's node.

[Line 7.01 in the treatise](treatise-linked.md#line-7.01)

### <a id="property-of"></a>property-of

**7.01** *Definition.* A **[property node](#property-node)** is a [node](#node) that [stands for](#stands-for) a [property](#property). A **[property-of](#property-of)** [edge](#edge) [runs from](#runs-from) a property node to a [concept node](#concept-node). It [claims](#claim): the property is a property of the [concept](#concept) of the [target](#target). The [source](#source) is then one of the target's property nodes. Tapestry's [name](#name) for the [type](#type) is `IS_A_PROPERTY_OF`. In Tapestry the edge does not reach the concept node in one step: it runs from a property node to the concept's primary property node, or, when the property is nested inside another, to that property's node.

[Line 7.01 in the treatise](treatise-linked.md#line-7.01)

## <a id="r"></a>R

### <a id="range"></a>range

**7.1** *Definition.* The **[range](#range)** of a [relation](#relation) is a [set](#set) to which everything the relation holds to must belong. A [property](#property)'s [values](#value) are what it holds to ([7.0](treatise-linked.md#line-7.0)), and an [element](#element) of a property's range is an **[allowed value](#allowed-value)**.

[Line 7.1 in the treatise](treatise-linked.md#line-7.1)

### <a id="range-of"></a>range-of

**13.31** *Definition.* A **[domain-of](#domain-of)** [edge](#edge) [runs from](#runs-from) a [set node](#set-node) to a [relation node](#relation-node). It [claims](#claim): the [set](#set) of the [source](#source) is the [domain](#domain) of the [relation](#relation) of the [target](#target). A **[range-of](#range-of)** edge runs from a set node to a relation node that is not a [property node](#property-node), and claims in the same way that the set of the source is the relation's [range](#range). A [property](#property)'s range is claimed by an [enumeration](#enumeration) edge ([7.3](treatise-linked.md#line-7.3)). Tapestry has no [names](#name) for these [types](#type) yet.

[Line 13.31 in the treatise](treatise-linked.md#line-13.31)

### <a id="reads-through"></a>reads through

**17.1** *Definition.* A [relation](#relation) **[reads through](#reads-through)** [nodes](#node) when an [edge](#edge) of its [type](#type) from a node to a node [claims](#claim) that the relation holds from what the first node [stands for](#stands-for) to what the second stands for ([4.41](treatise-linked.md#line-4.41)).

[Line 17.1 in the treatise](treatise-linked.md#line-17.1)

### <a id="reads-through-at-its-source"></a>reads through at its source

**18.1** *Definition.* A [relation](#relation) **[reads through at its source](#reads-through-at-its-source)** when an [edge](#edge) of its [type](#type) [claims](#claim) that the relation holds from what the edge's [source](#source) [stands for](#stands-for). It **[reads through at its target](#reads-through-at-its-target)** when the edge claims that the relation holds to what the edge's [target](#target) stands for.

[Line 18.1 in the treatise](treatise-linked.md#line-18.1)

### <a id="reads-through-at-its-target"></a>reads through at its target

**18.1** *Definition.* A [relation](#relation) **[reads through at its source](#reads-through-at-its-source)** when an [edge](#edge) of its [type](#type) [claims](#claim) that the relation holds from what the edge's [source](#source) [stands for](#stands-for). It **[reads through at its target](#reads-through-at-its-target)** when the edge claims that the relation holds to what the edge's [target](#target) stands for.

[Line 18.1 in the treatise](treatise-linked.md#line-18.1)

### <a id="record"></a>record

**4.06** *Primitive.* A **[record](#record)** is a lasting store: what is put in one stays there and can be found again. A [thing](#thing) kept in one is **[on record](#on-record)**.

[Line 4.06 in the treatise](treatise-linked.md#line-4.06)

### <a id="relation"></a>relation

**1.1** *Primitive.* A **[relation](#relation)** is a way one [thing](#thing) can stand to a thing, which may be the same thing or another. When one thing stands that way to a second, the relation holds from the first to the second.

[Line 1.1 in the treatise](treatise-linked.md#line-1.1)

### <a id="relation-node"></a>relation node

**13.0** *Definition.* A **[relation node](#relation-node)** is a [node](#node) that [stands for](#stands-for) a [relation](#relation) ([1.1](treatise-linked.md#line-1.1)). Its [name](#name) is the [type](#type) of the [edges](#edge) that [claim](#claim) the relation ([4.2](treatise-linked.md#line-4.2)). For short, **[the relation of](#the-relation-of)** a relation node is the relation it stands for.

[Line 13.0 in the treatise](treatise-linked.md#line-13.0)

### <a id="relational"></a>relational

**15.1** *Definition.* A [condition node](#condition-node) is **[relational](#relational)** when its [content](#content) [names](#name) a [relation node](#relation-node) ([13.0](treatise-linked.md#line-13.0)) and a second [node](#node). It then [stands for](#stands-for) the [condition](#condition) met by exactly the [things](#thing) from which the [relation](#relation) of the first holds to what the second stands for.

[Line 15.1 in the treatise](treatise-linked.md#line-15.1)

### <a id="requirement"></a>requirement

**8.0** *Definition.* A **[requirement](#requirement)** is what a line with that label demands of a [tapestry](#tapestry). A tapestry **[fulfils](#fulfils)** a requirement when what the requirement demands is [true](#true) of it. A tapestry is **[well-formed](#well-formed)** when it fulfils requirements 5.11, 5.44, 8.1, 8.21, 8.24, 8.25, 8.4, 8.5 and 8.51.

[Line 8.0 in the treatise](treatise-linked.md#line-8.0)

### <a id="rule"></a>rule

**3.0** *Primitive.* A **[concept](#concept)** is a **[rule](#rule)** of admission: something a [thing](#thing) either **[satisfies](#satisfies)** or does not. "Concept" and "rule" are two [names](#name) for one [sort](#sort) of thing. A rule **[admits](#admits)** what satisfies it.

[Line 3.0 in the treatise](treatise-linked.md#line-3.0)

### <a id="runs-from"></a>runs from

**4.2** *Definition.* An **[edge](#edge)** is a [claim](#claim) that a named [relation](#relation) ([1.42](treatise-linked.md#line-1.42)) holds from one [node](#node) to a node, which may be the same node or another ([1.1](treatise-linked.md#line-1.1)). The first node is its **[source](#source)** and the second its **[target](#target)**. The [name](#name) of the relation is its **[type](#type)**. An edge **[runs from](#runs-from)** its source to its target.

[Line 4.2 in the treatise](treatise-linked.md#line-4.2)

## <a id="s"></a>S

### <a id="same-as"></a>same-as

**17.0** *Definition.* A **[same-as](#same-as)** [edge](#edge) [runs from](#runs-from) a [node](#node) to a node. It [claims](#claim): the two nodes [stand for](#stands-for) one [thing](#thing) ([1.4](treatise-linked.md#line-1.4), [1.12](treatise-linked.md#line-1.12)). Tapestry has no [name](#name) for the [type](#type) yet.

[Line 17.0 in the treatise](treatise-linked.md#line-17.0)

### <a id="satisfies"></a>satisfies

**3.0** *Primitive.* A **[concept](#concept)** is a **[rule](#rule)** of admission: something a [thing](#thing) either **[satisfies](#satisfies)** or does not. "Concept" and "rule" are two [names](#name) for one [sort](#sort) of thing. A rule **[admits](#admits)** what satisfies it.

[Line 3.0 in the treatise](treatise-linked.md#line-3.0)

### <a id="schema"></a>schema

**7.21** *Definition.* The **[schema](#schema)** of a [concept](#concept) is a [set](#set) of [checkable](#checkable) [conditions](#condition) on [properties](#property) that is kept with the concept: for each property, that a [value](#value) lies in the [range](#range), and for some properties, that a value is present. A value is present in a [node](#node) when a [statement](#statement) in its [content](#content) [claims](#claim) that the property holds from the node to some [thing](#thing) ([7.0](treatise-linked.md#line-7.0)). Each condition of the schema is one of the concept's conditions ([3.1](treatise-linked.md#line-3.1)). The schema need not hold every condition of the concept, nor every checkable one. Meeting the schema makes no node an [instance](#instance): that is settled as 4.5 says. A **[schema node](#schema-node)** is a node that [stands for](#stands-for) a schema. A **[schema-of](#schema-of)** [edge](#edge) [runs from](#runs-from) a schema node to a [concept node](#concept-node). It claims: the schema is the schema of the concept of the [target](#target), so each of its conditions is one of that concept's conditions. Tapestry's [name](#name) for the [type](#type) is `IS_THE_JSON_SCHEMA_FOR`.

[Line 7.21 in the treatise](treatise-linked.md#line-7.21)

### <a id="schema-node"></a>schema node

**7.21** *Definition.* The **[schema](#schema)** of a [concept](#concept) is a [set](#set) of [checkable](#checkable) [conditions](#condition) on [properties](#property) that is kept with the concept: for each property, that a [value](#value) lies in the [range](#range), and for some properties, that a value is present. A value is present in a [node](#node) when a [statement](#statement) in its [content](#content) [claims](#claim) that the property holds from the node to some [thing](#thing) ([7.0](treatise-linked.md#line-7.0)). Each condition of the schema is one of the concept's conditions ([3.1](treatise-linked.md#line-3.1)). The schema need not hold every condition of the concept, nor every checkable one. Meeting the schema makes no node an [instance](#instance): that is settled as 4.5 says. A **[schema node](#schema-node)** is a node that [stands for](#stands-for) a schema. A **[schema-of](#schema-of)** [edge](#edge) [runs from](#runs-from) a schema node to a [concept node](#concept-node). It claims: the schema is the schema of the concept of the [target](#target), so each of its conditions is one of that concept's conditions. Tapestry's [name](#name) for the [type](#type) is `IS_THE_JSON_SCHEMA_FOR`.

[Line 7.21 in the treatise](treatise-linked.md#line-7.21)

### <a id="schema-of"></a>schema-of

**7.21** *Definition.* The **[schema](#schema)** of a [concept](#concept) is a [set](#set) of [checkable](#checkable) [conditions](#condition) on [properties](#property) that is kept with the concept: for each property, that a [value](#value) lies in the [range](#range), and for some properties, that a value is present. A value is present in a [node](#node) when a [statement](#statement) in its [content](#content) [claims](#claim) that the property holds from the node to some [thing](#thing) ([7.0](treatise-linked.md#line-7.0)). Each condition of the schema is one of the concept's conditions ([3.1](treatise-linked.md#line-3.1)). The schema need not hold every condition of the concept, nor every checkable one. Meeting the schema makes no node an [instance](#instance): that is settled as 4.5 says. A **[schema node](#schema-node)** is a node that [stands for](#stands-for) a schema. A **[schema-of](#schema-of)** [edge](#edge) [runs from](#runs-from) a schema node to a [concept node](#concept-node). It claims: the schema is the schema of the concept of the [target](#target), so each of its conditions is one of that concept's conditions. Tapestry's [name](#name) for the [type](#type) is `IS_THE_JSON_SCHEMA_FOR`.

[Line 7.21 in the treatise](treatise-linked.md#line-7.21)

### <a id="sentence"></a>sentence

**1.2** *Primitive.* A **[sentence](#sentence)** is a string of words that puts something forward as so. The sentence **[claims](#claim)** what it puts forward, and what it claims is its **[claim](#claim)**. A sentence is **[true](#true)** when [things](#thing) are as it claims, and **[false](#false)** when they are not.

[Line 1.2 in the treatise](treatise-linked.md#line-1.2)

### <a id="sequence"></a>sequence

**1.24** *Definition.* A **[sequence](#sequence)** under a [relation](#relation) is a number of [things](#thing) taken in order, in which the relation holds from each to the next. A **[loop](#loop)** is a sequence whose last thing is also its first.

[Line 1.24 in the treatise](treatise-linked.md#line-1.24)

### <a id="set"></a>set

**2.0** *Primitive.* A **[set](#set)** is a collection of [things](#thing), taken as one thing. The things collected are its **[elements](#element)**. **[Membership](#membership)** is the [relation](#relation) that holds from a thing to a set when the thing is an element of the set.

[Line 2.0 in the treatise](treatise-linked.md#line-2.0)

### <a id="set-node"></a>set node

**4.13** *Definition.* A **[concept node](#concept-node)** is a [node](#node) that [stands for](#stands-for) a [concept](#concept). A **[set node](#set-node)** is a node that stands for a [set](#set). For short, **[the concept of](#the-concept-of-a-concept-node)** a concept node is the concept it stands for, and **[the set of](#the-set-of-a-set-node)** a set node is the set it stands for.

[Line 4.13 in the treatise](treatise-linked.md#line-4.13)

### <a id="short-name"></a>short name

**8.51** *Requirement.* Every [concept node](#concept-node) has a **[short name](#short-name)**, by which its [values](#value) are marked in the [content](#content) of a [node](#node). No two concept nodes of one [author](#author) have the same short name. The need comes from 6.3: one node may be an [instance](#instance) of several [concepts](#concept), and its content must keep each concept's values apart.

[Line 8.51 in the treatise](treatise-linked.md#line-8.51)

### <a id="slots"></a>slots

**13.5** *Definition.* A **[frame](#frame)** is a [concept](#concept) whose [instances](#instance) each have exactly one [value](#value) for each of two or more of its [properties](#property) ([7.0](treatise-linked.md#line-7.0)), its **[slots](#slots)**. [Things](#thing) **[fill](#fill)** a frame when an instance of the frame has them as its values.

[Line 13.5 in the treatise](treatise-linked.md#line-13.5)

### <a id="sort"></a>sort

**1.31** *Definition.* A **[sort](#sort)** is a heading under which this treatise classes [things](#thing): thing, [set](#set), [concept](#concept), [condition](#condition), [sentence](#sentence), [statement](#statement), [author](#author), [observer](#observer), [node](#node), [concept node](#concept-node), [set node](#set-node), [property](#property), [property node](#property-node), [schema](#schema), [schema node](#schema-node), [tapestry](#tapestry), [requirement](#requirement), [lexicon entry](#lexicon-entry), [lexicon](#lexicon), [part of speech](#part-of-speech), [relation node](#relation-node), [frame](#frame), [moment](#moment), [timeline](#timeline), [period](#period), [condition node](#condition-node), [context](#context), [calendar](#calendar). Sorts overlap. A concept node is also a node, and everything is also a thing. The word "kind" is kept for 3.3.

[Line 1.31 in the treatise](treatise-linked.md#line-1.31)

### <a id="source"></a>source

**4.2** *Definition.* An **[edge](#edge)** is a [claim](#claim) that a named [relation](#relation) ([1.42](treatise-linked.md#line-1.42)) holds from one [node](#node) to a node, which may be the same node or another ([1.1](treatise-linked.md#line-1.1)). The first node is its **[source](#source)** and the second its **[target](#target)**. The [name](#name) of the relation is its **[type](#type)**. An edge **[runs from](#runs-from)** its source to its target.

[Line 4.2 in the treatise](treatise-linked.md#line-4.2)

### <a id="spans"></a>spans

**14.2** *Definition.* A **[period slot](#period-slot)** is a [slot](#slots) ([13.5](treatise-linked.md#line-13.5)) whose [values](#value) are [periods](#period). An [instance](#instance) of a [frame](#frame) **[spans](#spans)** its value for a period slot.

[Line 14.2 in the treatise](treatise-linked.md#line-14.2)

### <a id="stands-for"></a>stands for

**1.4** *Primitive.* One [thing](#thing) may **[stand for](#stands-for)** another, as a [name](#name) stands for what it names and a portrait for its sitter.

[Line 1.4 in the treatise](treatise-linked.md#line-1.4)

### <a id="start"></a>start

**14.1** *Definition.* A **[period](#period)** is a [set](#set) ([2.0](treatise-linked.md#line-2.0)) of [moments](#moment) of one [timeline](#timeline): those that are neither [earlier than](#earlier-than) one moment, the period's **[start](#start)**, nor [later than](#later-than) another, its **[finish](#finish)**, where the start is not later than the finish.

[Line 14.1 in the treatise](treatise-linked.md#line-14.1)

### <a id="stated-of-an-edge"></a>stated (of an edge)

**4.21** *Definition.* An [edge](#edge) is **[stated](#stated-of-an-edge)** when some [statement](#statement) [claims](#claim) it. An [observer](#observer) [accepts](#accepts) an edge when statements the observer accepts [entail](#entails) it.

[Line 4.21 in the treatise](treatise-linked.md#line-4.21)

### <a id="statement"></a>statement

**4.0** *Primitive.* A **[statement](#statement)** is a [sentence](#sentence) that someone has made, by saying it or by writing it down. Whoever made it is its **[author](#author)**. To **[state](#states)** something is to make a statement that [claims](#claim) it.

[Line 4.0 in the treatise](treatise-linked.md#line-4.0)

### <a id="states"></a>states

**4.0** *Primitive.* A **[statement](#statement)** is a [sentence](#sentence) that someone has made, by saying it or by writing it down. Whoever made it is its **[author](#author)**. To **[state](#states)** something is to make a statement that [claims](#claim) it.

[Line 4.0 in the treatise](treatise-linked.md#line-4.0)

### <a id="subject"></a>subject

**13.2** *Definition.* In a [statement](#statement) that a [relation](#relation) holds, or does not hold, from a to b ([4.03](treatise-linked.md#line-4.03)), a is the statement's **[subject](#subject)** and b its **[object](#object)**.

[Line 13.2 in the treatise](treatise-linked.md#line-13.2)

### <a id="subset"></a>subset

**2.4** *Definition.* S is a **[subset](#subset)** of T when every [element](#element) of S is an element of T. The same [relation](#relation) named from T's side: T **[includes](#includes)** S.

[Line 2.4 in the treatise](treatise-linked.md#line-2.4)

### <a id="subsumes"></a>subsumes

**3.3** *Definition.* [Concept](#concept) C **[subsumes](#subsumes)** concept D when the [intension](#intension) of C is a [subset](#subset) of the intension of D: every [condition](#condition) of C is also a condition of D. D is then **[a kind of](#a-kind-of)** C.

[Line 3.3 in the treatise](treatise-linked.md#line-3.3)

### <a id="suffices-for"></a>suffices for

**11.2** *Definition.* A [lexicon](#lexicon) **[suffices for](#suffices-for)** a [sentence](#sentence) ([1.2](treatise-linked.md#line-1.2)) when the sentence can be split into words and [names](#name), each of which an entry of the lexicon [stands for](#stands-for).

[Line 11.2 in the treatise](treatise-linked.md#line-11.2)

### <a id="suggestion"></a>suggestion

**12.5** *Definition.* A **[prescription](#prescription)** [edge](#edge) [runs from](#runs-from) a [concept node](#concept-node) to a concept node. It [claims](#claim): the [concept](#concept) of the [source](#source) [prescribes](#prescribes) the concept of the [target](#target). A **[prohibition](#prohibition)** edge claims that it [forbids](#forbids) it, and a **[suggestion](#suggestion)** edge that it [points to](#points-to) it. Each of the three [types](#type) has a second form, which claims the same [unless excepted](#unless-excepted). Tapestry has no [names](#name) for these types yet.

[Line 12.5 in the treatise](treatise-linked.md#line-12.5)

### <a id="suggests"></a>suggests

**12.2** *Definition.* A [thing](#thing) **[suggests](#suggests)** a [concept](#concept) when it [calls for](#calls-for) considering the concept.

[Line 12.2 in the treatise](treatise-linked.md#line-12.2)

### <a id="supersession"></a>supersession

**9.43** *Definition.* A **[supersession](#supersession)** [edge](#edge) [runs from](#runs-from) one [author](#author)'s [concept node](#concept-node) to another author's. It [claims](#claim): the [source](#source) is to be [adopted](#adopts) instead of the [target](#target) ([9.5](treatise-linked.md#line-9.5)). Nothing is removed by it. The target stays [on record](#on-record), and the edge is itself [stated](#states), for other [observers](#observer) to [accept](#accepts) or not. Tapestry's [name](#name) for the [type](#type) is `SUPERCEDES`.

[Line 9.43 in the treatise](treatise-linked.md#line-9.43)

### <a id="superset"></a>superset

**5.12** *Definition.* Where a [concept node](#concept-node) is the [source](#source) of exactly one [initiation](#initiation) [edge](#edge), the [target](#target) of that edge is the **[superset](#superset)** of the concept node.

[Line 5.12 in the treatise](treatise-linked.md#line-5.12)

## <a id="t"></a>T

### <a id="tapestry"></a>tapestry

**4.32** *Definition.* A **[tapestry](#tapestry)** is the [graph](#graph) ([4.3](treatise-linked.md#line-4.3)) drawn from one [record](#record) ([4.06](treatise-linked.md#line-4.06)). Its [nodes](#node) are all the nodes on that record ([4.1](treatise-linked.md#line-4.1)). Its [edges](#edge) are all the edges that the [statements](#statement) made [outright](#outright) ([19.1](treatise-linked.md#line-19.1)) in the [content](#content) of those nodes [claim](#claim) or [entail](#entails) ([4.2](treatise-linked.md#line-4.2), [4.22](treatise-linked.md#line-4.22)). The statements **[of](#of-a-tapestry)** a tapestry are the statements in the content of its nodes ([4.11](treatise-linked.md#line-4.11)).

[Line 4.32 in the treatise](treatise-linked.md#line-4.32)

### <a id="target"></a>target

**4.2** *Definition.* An **[edge](#edge)** is a [claim](#claim) that a named [relation](#relation) ([1.42](treatise-linked.md#line-1.42)) holds from one [node](#node) to a node, which may be the same node or another ([1.1](treatise-linked.md#line-1.1)). The first node is its **[source](#source)** and the second its **[target](#target)**. The [name](#name) of the relation is its **[type](#type)**. An edge **[runs from](#runs-from)** its source to its target.

[Line 4.2 in the treatise](treatise-linked.md#line-4.2)

### <a id="termination"></a>termination

**5.3** *Definition.* A **[termination](#termination)** [edge](#edge) [runs from](#runs-from) a [set node](#set-node) to any [node](#node). It [claims](#claim): the [target](#target) is an [element](#element) of the [set](#set) of the [source](#source). Tapestry's [name](#name) for the [type](#type) is `HAS_ELEMENT`.

[Line 5.3 in the treatise](treatise-linked.md#line-5.3)

### <a id="the-concept-of-a-concept-node"></a>the concept of (a concept node)

**4.13** *Definition.* A **[concept node](#concept-node)** is a [node](#node) that [stands for](#stands-for) a [concept](#concept). A **[set node](#set-node)** is a node that stands for a [set](#set). For short, **[the concept of](#the-concept-of-a-concept-node)** a concept node is the concept it stands for, and **[the set of](#the-set-of-a-set-node)** a set node is the set it stands for.

[Line 4.13 in the treatise](treatise-linked.md#line-4.13)

### <a id="the-condition-of"></a>the condition of

**15.0** *Definition.* A **[condition node](#condition-node)** is a [node](#node) that [stands for](#stands-for) a [condition](#condition) ([3.02](treatise-linked.md#line-3.02)). For short, **[the condition of](#the-condition-of)** a condition node is the condition it stands for. A **[condition-of](#condition-of)** [edge](#edge) [runs from](#runs-from) a condition node to a [concept node](#concept-node). It [claims](#claim): the condition of the [source](#source) is in the [intension](#intension) of the [concept](#concept) of the [target](#target). Tapestry has no [name](#name) for the [type](#type) yet.

[Line 15.0 in the treatise](treatise-linked.md#line-15.0)

### <a id="the-relation-of"></a>the relation of

**13.0** *Definition.* A **[relation node](#relation-node)** is a [node](#node) that [stands for](#stands-for) a [relation](#relation) ([1.1](treatise-linked.md#line-1.1)). Its [name](#name) is the [type](#type) of the [edges](#edge) that [claim](#claim) the relation ([4.2](treatise-linked.md#line-4.2)). For short, **[the relation of](#the-relation-of)** a relation node is the relation it stands for.

[Line 13.0 in the treatise](treatise-linked.md#line-13.0)

### <a id="the-set-of-a-set-node"></a>the set of (a set node)

**4.13** *Definition.* A **[concept node](#concept-node)** is a [node](#node) that [stands for](#stands-for) a [concept](#concept). A **[set node](#set-node)** is a node that stands for a [set](#set). For short, **[the concept of](#the-concept-of-a-concept-node)** a concept node is the concept it stands for, and **[the set of](#the-set-of-a-set-node)** a set node is the set it stands for.

[Line 4.13 in the treatise](treatise-linked.md#line-4.13)

### <a id="thing"></a>thing

**1.0** *Primitive.* A **[thing](#thing)** is whatever can be told apart from everything else.

[Line 1.0 in the treatise](treatise-linked.md#line-1.0)

### <a id="timeline"></a>timeline

**14.0** *Primitive.* A **[moment](#moment)** is a point in time, and a **[timeline](#timeline)** is a line of moments. Of two moments on one timeline, one may be **[earlier than](#earlier-than)** the other.

[Line 14.0 in the treatise](treatise-linked.md#line-14.0)

### <a id="true"></a>true

**1.2** *Primitive.* A **[sentence](#sentence)** is a string of words that puts something forward as so. The sentence **[claims](#claim)** what it puts forward, and what it claims is its **[claim](#claim)**. A sentence is **[true](#true)** when [things](#thing) are as it claims, and **[false](#false)** when they are not.

[Line 1.2 in the treatise](treatise-linked.md#line-1.2)

### <a id="type"></a>type

**4.2** *Definition.* An **[edge](#edge)** is a [claim](#claim) that a named [relation](#relation) ([1.42](treatise-linked.md#line-1.42)) holds from one [node](#node) to a node, which may be the same node or another ([1.1](treatise-linked.md#line-1.1)). The first node is its **[source](#source)** and the second its **[target](#target)**. The [name](#name) of the relation is its **[type](#type)**. An edge **[runs from](#runs-from)** its source to its target.

[Line 4.2 in the treatise](treatise-linked.md#line-4.2)

## <a id="u"></a>U

### <a id="unit"></a>unit

**20.1** *Definition.* A **[calendar](#calendar)** on a [timeline](#timeline) is a [set](#set) of [periods](#period) of the timeline, its **[units](#unit)**, no two of which share a [moment](#moment).

[Line 20.1 in the treatise](treatise-linked.md#line-20.1)

### <a id="units-after"></a>units after

**20.21** *Definition.* In a [calendar](#calendar), a [unit](#unit) q is n **[units after](#units-after)** a unit p when p [precedes](#precedes) q and exactly n − 1 of the calendar's units are preceded by p and precede q. Then p is n **[units before](#units-before)** q.

[Line 20.21 in the treatise](treatise-linked.md#line-20.21)

### <a id="units-before"></a>units before

**20.21** *Definition.* In a [calendar](#calendar), a [unit](#unit) q is n **[units after](#units-after)** a unit p when p [precedes](#precedes) q and exactly n − 1 of the calendar's units are preceded by p and precede q. Then p is n **[units before](#units-before)** q.

[Line 20.21 in the treatise](treatise-linked.md#line-20.21)

### <a id="units-long"></a>units long

**20.2** *Definition.* A [period](#period) is n **[units long](#units-long)** in a [calendar](#calendar) when it [includes](#includes) ([2.4](treatise-linked.md#line-2.4)) exactly n of the calendar's [units](#unit), and each of its [moments](#moment) is an [element](#element) of one of them. Some periods, no two of which share a moment, are n units long **[in all](#in-all)** when their numbers of units, counted one period after another, come to n.

[Line 20.2 in the treatise](treatise-linked.md#line-20.2)

### <a id="unless-excepted"></a>unless excepted

**12.41** *Definition.* In a [view](#view), a [concept](#concept) C [prescribes](#prescribes) D **[unless excepted](#unless-excepted)** when every [instance](#instance) of C [calls for](#calls-for) D, except the instances of [narrower](#narrower) concepts that, in that view, [forbid](#forbids) D, strictly or unless excepted, or are [stated](#states) not to prescribe D ([4.03](treatise-linked.md#line-4.03)), and except the [things](#thing) that, in that view, [bar](#bars) D or are stated not to call for D. Forbidding and [pointing to](#points-to), unless excepted, are defined in the same way. Forbidding D gives way to a narrower concept that prescribes D or is stated not to forbid it, and to a thing that calls for D or is stated not to bar it. Pointing to D gives way to a narrower concept stated not to point to it, and to a thing stated not to [suggest](#suggests) it.

[Line 12.41 in the treatise](treatise-linked.md#line-12.41)

## <a id="v"></a>V

### <a id="valid"></a>valid

**7.22** *Definition.* A [node](#node) is **[valid](#valid)** for a [concept](#concept) when its [content](#content) [meets](#meets) every [condition](#condition) of the concept's [schema](#schema).

[Line 7.22 in the treatise](treatise-linked.md#line-7.22)

### <a id="value"></a>value

**7.0** *Definition.* A **[property](#property)** of a [concept](#concept) is a named [relation](#relation) that holds from each [instance](#instance) of the concept to at most one [thing](#thing). That thing is the instance's **[value](#value)** for the property.

[Line 7.0 in the treatise](treatise-linked.md#line-7.0)

### <a id="vertical-integration"></a>vertical integration

**6.1** *Definition.* **[Vertical integration](#vertical-integration)** is integration by a [propagation](#propagation) [edge](#edge) or a [termination](#termination) edge.

[Line 6.1 in the treatise](treatise-linked.md#line-6.1)

### <a id="view"></a>view

**9.11** *Definition.* The **[view](#view)** of an [observer](#observer) is the [set](#set) of [statements](#statement) of the [tapestry](#tapestry) that the observer [accepts](#accepts) ([4.04](treatise-linked.md#line-4.04)).

[Line 9.11 in the treatise](treatise-linked.md#line-9.11)

## <a id="w"></a>W

### <a id="well-formed"></a>well-formed

**8.0** *Definition.* A **[requirement](#requirement)** is what a line with that label demands of a [tapestry](#tapestry). A tapestry **[fulfils](#fulfils)** a requirement when what the requirement demands is [true](#true) of it. A tapestry is **[well-formed](#well-formed)** when it fulfils requirements 5.11, 5.44, 8.1, 8.21, 8.24, 8.25, 8.4, 8.5 and 8.51.

[Line 8.0 in the treatise](treatise-linked.md#line-8.0)
