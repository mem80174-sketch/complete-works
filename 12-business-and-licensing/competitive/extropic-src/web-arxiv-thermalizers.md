Page image: https://arxiv.org/abs/2608.01615v2/CompiledEcoPopRelativeError.png

Thermalizing Stochastic Programs

 arXiv:2608.01615v2 [cs.ET] 13 Aug 2026

# Thermalizing Stochastic Programs

 Mirko Amico Affiliation: Extropic Corporation, San Francisco, California 94111, USA Andraž Jelinčič Affiliation: Extropic Corporation, San Francisco, California 94111, USA Colin Oscar Nancarrow Affiliation: Extropic Corporation, San Francisco, California 94111, USA Leo Tyrpak Affiliation: Extropic Corporation, San Francisco, California 94111, USA David Roberts Affiliation: Extropic Corporation, San Francisco, California 94111, USA Seth Morton Affiliation: Extropic Corporation, San Francisco, California 94111, USA Dalton Sakthivadivel Affiliation: CUNY Graduate Center, New York, NY, USA Affiliation: Extropic Corporation, San Francisco, California 94111, USA Ashwin Gopal Affiliation: Extropic Corporation, San Francisco, California 94111, USA Guillaume Verdon Affiliation: Extropic Corporation, San Francisco, California 94111, USA 

August 24, 2026

###### Abstract

We present a set of tools for mapping general stochastic programs to thermodynamic hardware designed for energy-efficient stochastic sampling. Given a target stochastic program expressed as a Directed Factor Graph (DFG) of stochastic channels, or equivalently as a Parametrized Stochastic Circuit (PSC), we first introduce a method to approximately compile each factor in the DFG to an Energy-Based Model (EBM) that is native to the hardware. We then analyze how the error of the compiled DFG accumulates from the per-factor errors, and introduce two training refinements, context matching and trajectory-level REINFORCE post-training, which can reduce the residual error left by training each factor in isolation. The thermalizers framework takes a stochastic program expressed in the torx library and replaces its factors with thermodynamic kernels implemented and sampled using the thrml library. We demonstrate it on several example applications, including a market simulator that learns the joint day-to-day dynamics of a panel of financial time series from recorded market history alone, a probabilistic model from mathematical ecology, Gibbs sampling of an EBM the hardware cannot natively express, and a sequential Bayesian design loop over a Gaussian stochastic circuit.

## I Introduction

Generative artificial intelligence has found application across a broad range of industries and increasingly supplies expert-level capabilities on-demand. The continued development of artificial intelligence systems with growing capabilities has come with increased energy requirements over the past several years [82, 25, 44], following the discovery of neural scaling laws and the rapid expansion in system sizes and flop throughput of digital hardware [49, 43, 74]. This expansion is already responsible for the revitalization of previously stagnant electricity demand in advanced economies [44]. Today, the bulk of AI training and inference is carried out in a relatively small number of data centers, the largest of which draw power comparable to that of a large city. Realizing artificial intelligence as a general-purpose technology, deployed pervasively rather than consumed as a centrally metered service, requires reducing the energy cost of AI algorithms by orders of magnitude.

Physics-based or ‘analog’ devices, such as photonic [77, 6], stochastic [26, 84] and neuromorphic [63, 24, 61] chips fall under a broad umbrella of post-digital computing paradigms that show great promise in this direction. Among these, probabilistic computers built from probabilistic-bit (p-bit) arrays [12, 18] and continuous-variable thermodynamic computers [56, 22, 20, 3, 62] are the closest relatives of the thermodynamic computers we consider here, discrete stochastic devices that relax to the equilibrium distribution of a programmable energy function through their physical dynamics. Simulations of denoising-based generative algorithms running on such devices [45] suggest that non-trivial inference tasks can be executed with as little as $10^{-4}$ or even $10^{-6}$ of the energy required by GPUs.

A general method for executing stochastic programs on this class of hardware has been missing until now. Existing programming models for such devices usually restrict attention to problems the hardware expresses natively. Ising machines minimize quadratic costs programmed directly into their couplings [66], and analog Langevin devices perform linear algebra through relaxation to a Gaussian stationary distribution, such that the solution of a linear system is read off as the stationary mean and the matrix inverse as the stationary covariance [3]. A differentiable programming framework over probabilistic modes and mixtures thereof broadens the continuous-variable repertoire considerably, up to and including deep neural network inference [56]. Invertible logic encodes a Boolean relation in the ground states of a synthesized energy function [12]. However, these constructions are either tied to a single target fixed in advance or confined to continuous-variable equilibrium dynamics, and none of them extends to the execution of a general stochastic program.

An equilibrium distribution of an energy function is an undirected object with no notion of input or output. A stochastic program<sup>1</sup><sup>1</sup> 1 We define here an object distinct from what appears in the unrelated field of stochastic programming in mathematical optimization., on the other hand, is a directed composition of conditional distributions, each of which maps a set of input variables to a set of output variables. Any general execution method must therefore translate between the two representations, and the errors introduced by this translation can accumulate over the course of the program. The perspective we adopt is that the energy-based model underlying the hardware supplies the instruction set of a probabilistic computer, whose single primitive is the Gibbs update of its p-bits under a programmable energy.

In this manuscript, we show how to execute programs written in the framework of Ref. [84], which describes a stochastic program as a directed composition of local stochastic operations, or factors, on thermodynamic hardware. When a subset of the variables of a thermodynamic computer is held fixed, the device samples from the conditional distribution of the remaining variables, so that a single choice of energy function realizes a probabilistic transition kernel from the clamped variables to the free variables. We call this object a thermodynamic kernel. The thermodynamic kernel is the basic instruction from which our programs are assembled. By tuning the thermodynamic kernel’s parameters appropriately, we can sample from a broad class of probabilistic transition kernels even when the device is restricted in the distributions it can natively support. Our method, which we call variational compilation, adjusts the energy function of each kernel to minimize the relative entropy between the kernel and the local operation it must reproduce, one factor of the program at a time.

We detail several methods to obtain the kernel parameters, analyze how the compilation errors of individual kernels compound or dissipate through the composed program, and describe post-training procedures, at the level of full trajectories, that reduce the residual error of the executed program. We demonstrate the framework by training EBMs to approximate the local rules of a biased random walk, a birth-death process, the day-to-day dynamics of a panel of financial time series learned from recorded market history, a Gibbs sweep for an EBM with interactions not native to the hardware, and a Gaussian stochastic circuit. All demonstrations are executed in software, based on the device model of Ref. [45].

The manuscript is organized as follows. Section II introduces the hardware platform, thermodynamic hypergraphical models, which serve as the compilation substrate, and directed factor graphs, which we use to describe generic stochastic programs. Section III develops the training framework, from the variational compilation of a single factor to the choice of input distribution, pre-compiled kernel libraries, trajectory-level REINFORCE post-training of the composed program, organized around an error-propagation bound that connects per-factor, trajectory, and readout errors. Section IV demonstrates the framework on the examples listed above. Section V closes with a discussion of the framework and open questions. The appendices collect the derivations and implementation details omitted from the main text.

Figure 1: The framework operates on three levels. (top) At the highest level of abstraction, the stochastic program is a directed factor graph of Markov kernels, or equivalently a parametrized stochastic circuit [84], passing wire variables $z_{\ell}$ from the program’s inputs to its output. (middle) Each factor of the DFG is compiled to a thermodynamic kernel, a conditional distribution obtained from an EBM by clamping the input spins $x$ (orange), marginalizing hidden spins $w$ (yellow) and normalizing over the output spins $y$ (maroon). (bottom) The compiled kernel is laid out spatially on a region of the thermodynamic hardware, a Thermodynamic Sampling Unit (TSU), whose physical dynamics samples it natively.

## II Background and preliminaries

In this Section we define the objects used in the rest of the manuscript. Thermodynamic Hypergraphical Models (THMs) are defined in § II.1. THMs are a special class of energy-based models and provide an abstract representation of possible hardware substrates. The hardware platform that we compile to in the examples of § IV is described in § II.2. To represent information processing from inputs to outputs, we use Directed Acyclic Graphs (DAG) of stochastic factors. In the literature [33], DAGs of stochastic factors are known as directed factor graphs; we define them in § II.3. An equivalent framework for representing stochastic programs is the one of parametrized stochastic circuits. These are equivalent to DAGs of stochastic factors and described briefly in § II.4. More details on the PSC framework are given in the companion paper [84]. Most models in this manuscript will be structured as a DFG at the top level, where each factor inside the DFG is a stochastic kernel, which can then be mapped to thermodynamic hardware via a THM. Figure 1 gives a visual overview of the framework and how the different objects presented in this Section interact with each other.

### II.1 Thermodynamic hypergraphical models

An energy-based model is a family of probability distributions of the form

$p_{\varphi}(s)=\frac{1}{Z_{\varphi}}e^{-E_{\varphi}(s)},$

(1)

referred to as the Boltzmann distribution, where

$Z_{\varphi}=\sum_{x\in\mathcal{X}}e^{-E_{\varphi}(x)}$

is a normalizing constant called the partition function. A Thermodynamic Hypergraph Model is an energy-based model defined on a finite hypergraph $G=(V,\mathcal{E})$,

$E_{\varphi}(s)=-\sum_{e\in\mathcal{E}}J_{e}\prod_{v_{i}\in e}s_{i}\qquad s\in\{-1,1\}^{n},$

(2)

where $\varphi=\{J_{e}\}_{e\in\mathcal{E}}$ and $n=|V|$. The order of the model is $\max_{e\in\mathcal{E}}|e|$. Note that in the machine-learning literature Boltzmann machines usually take values in $\{0,1\}$; one translates to the bipolar setting above with the mapping $s_{i}\mapsto 2s_{i}-1$.

We will sample from this Boltzmann distribution using Gibbs sampling [35, 34, 37], wherein we define a Markov chain that resamples spins according to

$p_{\varphi}(s_{i}=1\mid s_{\setminus i})=\sigma\left(2\sum_{e\ni i}J_{e}\prod_{j\in e\setminus\{i\}}s_{j}\right),$

(3)

where $s_{\setminus i}$ denotes the state of all spins other than $s_{i}$. The equilibrium distribution of this chain can be shown to yield Eq. (1). The thrml software library [29] allows for seamless definition and sampling of THMs.

A THM of order $2$ is also called a Boltzmann machine (BM),

$E_{\varphi}(s_{1},\ldots,s_{n})=-\sum_{\{i,j\}\in\mathcal{E}}J_{i,j}s_{i}s_{j}-\sum_{i}h_{i}s_{i}.$

(4)

We emphasize this as most of our examples only use pairwise interactions, yet we keep the framework general in order to facilitate future developments. A chromatic partition of $V$ assigns spins to blocks in which no two vertices share a hyperedge [37]. The spins of a block are conditionally independent given the rest of the configuration, so a block update, in which each spin of the block draws from its neighborhood conditional [35] resamples the whole block at once. We call a step of resampling all spins from a block, or just one spin, a Gibbs update.

In order for a THM to represent a Markov kernel, we impose a certain structure on it. Specifically, we partition the graph’s vertices $V=V_{\text{in}}\cup V_{\text{hidden}}\cup V_{\text{out}}$. We call the input nodes $x\in V_{\text{in}}$, the hidden nodes $w\in V_{\text{hidden}}$ and the output nodes $y\in V_{\text{out}}$ so the full state is $s=(x,w,y)\in\{-1,1\}^{n}$ with $n=n_{\mathrm{in}}+n_{h}+n_{\mathrm{out}}$. Note that unlike Restricted Boltzmann Machines (RBMs) where hidden nodes represent one color block and visible nodes represent the other color block, we make no such assumptions. The input-hidden-output partition need not relate to the graph coloring used for block-Gibbs sampling. During inference, we are given input $x$ and would like to sample $y$ (or sometimes the opposite), the hidden nodes $w$ being used only to enrich the hypothesis class of our models.

We can write the joint distribution over all node types as

$\displaystyle p_{\varphi}(x,w,y)=\frac{1}{Z_{\varphi}}e^{-E_{\varphi}(x,w,y)}.$

We get a joint distribution over $(x,y)$ by marginalising over hidden nodes,

$\displaystyle p_{\varphi}(x,y)=\sum_{w}p_{\varphi}(x,w,y).$

On hardware this corresponds to discarding the values of the hidden nodes when reading out the final node configuration. Further marginalizations over $x$ and $y$ yield the distributions $p_{\varphi}(y)$ and $p_{\varphi}(x)$, respectively.

Concretely, we would like to sample from the forward distribution

$\displaystyle\tilde{P}^{F}(y\mid x;\varphi)$

$\displaystyle=p_{\varphi}(y\mid x)=\frac{p_{\varphi}(x,y)}{p_{\varphi}(x)}$

$\displaystyle=\frac{1}{Z^{F}(x;\varphi)}\sum_{w}e^{-E_{\varphi}(x,w,y)},$

(5)

where $Z^{F}(x;\varphi)=\sum_{w,y}e^{-E_{\varphi}(x,w,y)}$ is the normalizing constant for a fixed $x$. To sample $y$ conditioned on an input state $x$, we first clamp the input nodes $x$, then run Gibbs updates on $(w,y)$ and then read $y$.

We will also use the backward distribution,

$\displaystyle\tilde{P}^{B}(x\mid y;\varphi)$

$\displaystyle=p_{\varphi}(x\mid y)=\frac{p_{\varphi}(x,y)}{p_{\varphi}(y)}.$

(6)

The backward distribution can be sampled analogously, with the roles of $x$ and $y$ interchanged. We suppress the parameter subscript $\varphi$ when it is not needed, writing $\tilde{P}^{F}(\cdot\mid x)$. It is the forward $\tilde{P}^{F}$ that is optimized at compile time to match a target conditional, a procedure we expand on in § III.1. The backward $\tilde{P}^{B}$ is the Bayes inverse of $\tilde{P}^{F}$ against the implicit prior $p_{\varphi}(x)\propto Z^{F}(x)$ that the construction imposes on $x$.

The forward $\tilde{P}^{F}$ does not fully determine the backward $\tilde{P}^{B}$. For any real-valued function $\lambda$ of the input alone, the shifted energy

$E_{\varphi,\lambda}(x,w,y):=E_{\varphi}(x,w,y)-\lambda(x)$

(7)

defines conditionals $\tilde{P}^{F}_{\lambda}$ and $\tilde{P}^{B}_{\lambda}$ through the same construction. Because $e^{\lambda(x)}$ depends only on $x$, it factors out of the sums over $w$ and $y$ in the forward normalization and cancels,

$\tilde{P}^{F}_{\lambda}(y\mid x)\;=\;\tilde{P}^{F}(y\mid x).$

(8)

The forward is invariant under this shift. The backward is not,

$\tilde{P}^{B}_{\lambda}(x\mid y)\;\propto\;e^{\lambda(x)}\,\sum_{w}e^{-E_{\varphi}(x,w,y)},$

(9)

which corresponds to reweighting the implicit prior to $p_{\varphi,\lambda}(x)\propto e^{\lambda(x)}\,Z^{F}(x)$. Forward compilation thus determines an equivalence class of energies related by shifts supported on the input. We can fix a representative of this equivalence class by choosing the function $\lambda$, which leaves $\tilde{P}^{F}$ unchanged. This is just a convention when considering a single conditional but it starts to matter once forward-compiled conditionals are tiled together. Appendix H goes into more details on how the backward can be compiled.

### II.2 Hardware platform

Extremely energy efficient thermodynamic computing architectures can be assembled using electronic circuits of subthreshold CMOS transistors whose per-site effective conductance and temperature are voltage-programmable [32]. An example implementation of this concept, which we refer to as Z1, was described in Ref. [45]. This hardware would support pairwise Ising [66] energies $E(s)=-\frac{1}{2}s^{\top}Js-h^{\top}s$ on a fixed planar topology. The Z1 topology is a sparse, locally connected, 2-colorable graph, where each node supports two different couplings per edge (one per direction; see below for details). In particular, we have a set of nodes $V$ (of size $n=|V|$) connected with a set of edges $\mathcal{E}$. The graph is mostly regular with degree 16, and is locally connected: the nodes are laid out on a 2D plane and connected only to nearby nodes (for more details see § II.2.1). Since the graph is 2-colorable, there exist sets $V_{1}$ and $V_{2}$ such that $V_{1}\cup V_{2}=V$, $V_{1}\cap V_{2}=\varnothing$, and for all $\{u,v\}\in\mathcal{E}$ we have $|\{u,v\}\cap V_{1}|=|\{u,v\}\cap V_{2}|=1$. For each $v\in V$ we define the set of its neighbors as $N(v)\coloneqq\big\{u\in V\,|\,\{u,v\}\in\mathcal{E}\big\}$. Each node $v$ has a bias $h_{v}$ and couplings $\mathbf{J}_{v}\coloneqq\big(J_{v}^{u}\big)_{u\in N(v)}$, and at any given time has a state $s_{v}\in\{-1,1\}$. We write $\mathbf{s}\coloneqq\big(s_{v}\big)_{v\in V}$, $\mathbf{J}\coloneqq\big(\mathbf{J}_{v}\big)_{v\in V}$, $\mathbf{h}=\big(h_{v}\big)_{v\in V}$, and $\varphi\coloneqq(\mathbf{h},\mathbf{J})$. In practice, these nodes are an array of p-bits [12, 13, 10, 1, 45, 47, 18, 70] initialized in some initial configuration and interact according to a programmed set of couplings and biases.

We define the update probability of a node $v\in V$ as

$p_{v}(\mathbf{s})\coloneqq\sigma\Big(2\,h_{v}+2\sum_{u\in N(v)}s_{u}J_{v}^{u}\Big),$

(10)

the analog of Eq.(3) for this setting. The chip performs block Gibbs sampling [35, 34, 37] by first resampling every node $v\in V_{1}$, setting $s_{v}=1$ with probability $p_{v}(\mathbf{s})$ and $s_{v}=-1$ otherwise. Since this depends only on the states of the nodes in $V_{2}$, all nodes in $V_{1}$ can be updated in parallel. The same is then done for $V_{2}$. These two block updates constitute one Gibbs iteration. The Z1 chip will perform Gibbs sampling extremely rapidly and cheaply: the entire chip has $\sim$ 250,000 nodes, each Gibbs iteration is estimated to cost approximately $3\times 10^{-10}\,\mathrm{J}$, and the chip will perform between $10^{6}$ and $10^{7}$ Gibbs iterations per second.

Note that $J_{v}^{u}$ need not equal $J_{u}^{v}$. When they are equal for every edge, the model is a Boltzmann machine. In that case, writing $J_{uv}\coloneqq J_{u}^{v}=J_{v}^{u}$ for each edge, we can define an energy function analogous to Eq. (4)

$E(\mathbf{s};\varphi)\coloneqq-\sum_{v\in V}s_{v}h_{v}\,-\,\sum_{\{u,v\}\in\mathcal{E}}s_{v}s_{u}J_{uv}$

(11)

such that the Gibbs sampling Markov chain converges to the stationary distribution

$p_{\varphi}(\mathbf{s})=\frac{1}{Z_{\varphi}}e^{-E(\mathbf{s};\varphi)}\quad\text{where}\;Z_{\varphi}=\sum_{\mathbf{s}^{\prime}\in\{-1,1\}^{n}}e^{-E(\mathbf{s}^{\prime};\varphi)}.$

(12)

BMs can be trained using Contrastive Divergence (CD) [41], a sampling-based algorithm that requires very little computation beyond the sampling itself, making it particularly well suited to our hardware. In each training step, CD compares two sets of statistics: a positive phase that lowers the energy of states consistent with the training data, and a negative phase that raises the energy of states the model currently favors.

If some edges are asymmetric (i.e., $J_{v}^{u}\neq J_{u}^{v}$), the Gibbs sampling dynamics no longer obeys detailed balance. The Markov chain still has a stationary distribution (provided all couplings are finite), but this distribution generally does not admit a closed-form expression, and it is unclear how to train such a model. A viable learning rule for the asymmetric case could be very impactful, but we consider this unlikely given that the problem appears intractable. For this reason, the rest of this document focuses on the symmetric case, i.e., on Boltzmann machines.

#### II.2.1 Architecture

Nodes in the Z1 chip are arranged on a 2D grid (each node has two integer-valued coordinates). A node at position $(x,y)$ with connection rule $(a,b)$ is connected to the four nodes at $(x+a,y+b)$, $(x-b,y+a)$, $(x-a,y-b)$, $(x+b,y-a)$. All nodes in Z1 have connection rules $(1,0)$, $(2,1)$, $(2,3)$, $(4,1)$, giving degree 16 (except at grid boundaries where some edges fall outside the grid). All edges are short, with the longest having Euclidean length $\sqrt{17}\approx 4.1$ grid units. A visual representation of the device connectivity for a $21\times 21$ grid is shown in Figure 2, panel (c).

When using a grid of $L^{2}$ nodes as a BM for $d$-dimensional data, we randomly designate $d$ of the $L^{2}$ nodes as visible (one per data dimension); the remaining $L^{2}-d$ nodes become hidden (latent variables). The hidden nodes’ effective depth is determined by their graph distance to the nearest visible node, giving rise to an emergent layer structure akin to a deep Boltzmann machine (Fig. 2 panel (b)).

Figure 2: Z1 architecture. (a) A small nearest-neighbor grid with randomly chosen visible nodes (red outlines). Nodes are colored in a bipartite pattern; all nodes of one color can be updated simultaneously during Gibbs sampling. (b) The same graph rearranged into layers based on graph distance from the nearest visible node, revealing an emergent deep Boltzmann machine structure. (c) Z1 connectivity on a $21\times 21$ grid: all edges from a single highlighted node are shown in red.

#### II.2.2 Operation

In addition to performing Gibbs sampling (with fixed couplings, biases and temperature), the chip supports other operations:

1. 1.

Readout: reading the current state of some nodes and sending them to the host. This costs about as much energy as $10^{2}$–$10^{3}$ Gibbs iterations.
2. 2.

Coupling flashing: receiving a new set of couplings and biases from the host. This is significantly more expensive than readout.
3. 3.

Clamping: setting some nodes into “clamped” mode so they are not updated during Gibbs sampling. About as expensive as coupling flashing.

As long as coupling re-flashing is infrequent (no more than about once per second), the chip can sample from Boltzmann distributions with extraordinary speed and energy efficiency. A more detailed breakdown of the energy cost of the hardware operations is given in Appendix B.

### II.3 Directed factor graphs

Having reviewed how an EBM/THM can be used as a stochastic kernel in § II.1, we can now construct a directed acyclic graph of stochastic kernels, also known as a DFG [33, 84].

A DFG is a directed acyclic graph where each node holds a stochastic kernel and each directed edge carries some random variable sampled as an output of one stochastic kernel to be then used as input to a subsequent stochastic kernel. This structure is similar to that of directed graphical models [8].

A DFG hosts kernels $P_{1},\ldots,P_{L}$. Each kernel $P_{\ell}$ is a function $P_{\ell}(y\mid x;\phi_{\ell})$ of an input $x$ and an output $y$, parametrized by $\phi_{\ell}\in\Phi_{\ell}\subseteq\mathbb{R}^{d_{\ell}}$. A kernel is a conditional distribution over its outputs, implying

$\displaystyle P_{\ell}(y\mid x;\phi_{\ell})\geq 0,\quad\sum_{y}P_{\ell}(y\mid x;\phi_{\ell})=1.$

(13)

We shall sometimes omit the dependence on $\phi_{\ell}$ when convenient. We call $P_{j}$ a parent of $P_{\ell}$ if there is a directed edge from $P_{j}$ to $P_{\ell}$, i.e., the output of $P_{j}$ serves as an input to $P_{\ell}$, and we write $\mathrm{pa}(\ell)$ for the set of $P_{\ell}$’s parents. We assume a topological ordering: all parents appear before their children, so if $P_{j}$ is a parent of $P_{\ell}$, then $j<\ell$. Writing $z_{\ell}$ for the random variable on the wire leaving kernel $\ell$ (with $z_{0}$ denoting the DFG’s global input, carried by edges with dangling sources) and $z_{\mathrm{pa}(\ell)}\coloneqq(z_{j})_{j\in\mathrm{pa}(\ell)}$ for the tuple of kernel $\ell$’s parent wires, the full DFG defines a joint distribution over all of its wires by ancestral sampling along the DAG:

$P^{\mathrm{DFG}}_{\phi}\big(z_{1},\ldots,z_{L}\mid z_{0}\big)\coloneqq\prod_{\ell=1}^{L}P_{\ell}\big(z_{\ell}\mid z_{\mathrm{pa}(\ell)};\phi_{\ell}\big).$

We call the tuple $z_{0:L}=(z_{0},\ldots,z_{L})$ of all wire variables a trajectory of the DFG. When stating losses and gradient identities it is convenient to treat the DAG as a chain, $\mathrm{pa}(\ell)=\{\ell-1\}$, which loses no generality: relabel the kernels topologically and let each wire carry forward, unchanged, every earlier variable that a later kernel still needs, so that each kernel reads only the wire before it. Implementations keep the original DAG; the chain form is purely a notational device, and we use it throughout § III.

The DFG could also have designated outputs, which could be any subset of the DFG’s variables $z_{\mathrm{out}}\coloneqq\big(z_{s}\big)_{s\in S}$ for some $S\subset\{1,\ldots,L\}$. This then means that the DFG itself becomes a kernel if we marginalize out all $z_{\ell}$ for $\ell\not\in S$:

$P^{\mathrm{out}}(z_{\mathrm{out}}\mid z_{0};\phi)=\sum_{(z_{\ell})_{\ell\not\in S}}P^{\mathrm{DFG}}_{\phi}\big(z_{1},\ldots,z_{L}\mid z_{0}\big).$

More generally, we call any map $R$ from trajectories to some observable a readout of the DFG, and write $R_{\#}P$ for the distribution of $R(z_{0:L})$ when $z_{0:L}\sim P$; reading out a designated output is the special case $R(z_{0:L})=z_{\mathrm{out}}$. Conversely, any kernel can also be written as a DFG of several factors. Therefore, each DFG has infinitely many equivalent DFGs. The exact choice of DFG representation we use to represent some stochastic program is therefore largely dependent on what we want to convey and what kinds of kernels we consider as our basic building blocks. As we will see in the next section, the granularity we choose for our DFG (do we use a few complicated factors or many simple ones) can greatly influence how and how well the DFG gets variationally compiled.

While we say that a kernel abstractly represents a conditional distribution $P_{\ell}(y\mid x;\phi_{\ell})$, we do not always assume that we have access to a closed form expression for this conditional distribution. In some cases we might only be able to efficiently sample from the conditional distribution, or we might only have access to samples from the joint trajectory distribution $(z_{1},\ldots,z_{L})\sim P^{\mathrm{DFG}}_{\phi}$. However, as we will see in the next section, the type of information we have about the kernels being compiled determines the type of compilation method we can use for them.

### II.4 Parametrized stochastic circuits

An architecture-level companion object to the DFG is a Parametrized Stochastic Circuit, introduced by the torx framework [84]. A PSC is a DFG whose kernels are grouped into ordered layers of disjoint-support gates for parallel execution. The two describe the same class of stochastic programs and serve the same goal of characterizing the set of algorithms that can be run on our hardware. PSCs correspond more closely to how circuits are designed in quantum computers while DFGs are inspired by graphical models. Different audiences might prefer a different way to visualize identical frameworks. We show the equivalence in Figure 3.

PSCs are hardware-agnostic by design and the same logical circuit can compile to different backends: a software simulator, the XTR-0 test chip (see [84]), or Z1. Within a PSC, wires may carry a discrete or a continuous state and all stochasticity is localized to the gate kernels. Kernels are built up by composing smaller kernels, with the atomic kernels called elementary gates. Examples of such gates include $PNOT(p)$ which acts on one bit and flips its state with probability $p$. Gates acting on different bits combine into a single layer by tensor product, for example in Fig. 3 the first layer is $F_{1}\otimes F_{2}$ acting on bits $x_{1},x_{2}$ independently.

Figure 3: Example of the equivalence between the directed factor graph view and the parametrized stochastic circuits view of a given stochastic program. PSCs organize operations more explicitly than a DFG, collecting them in layers that run simultaneously, which makes PSCs more natural when considering how a program is executed on hardware. On the other hand, DFGs hide some of these details away in favor of a clearer view of the relationship between operations. This resembles algorithmic reasoning more closely. Despite their graphical differences, the two frameworks are equivalent.

## III Training

Training turns a stochastic program into a hardware-executable form. Its input is a target program: a DAG of kernels in the sense of § II.3, whose kernels we label $P_{\ell}$, $\ell=1,\ldots,L$ (in the chain form introduced there), together with a distribution $q_{0}$ for the program’s global input $z_{0}$. From the target, we construct a model program on the same DAG by replacing every kernel with a thermodynamic kernel $\tilde{P}^{F}_{\ell}(\cdot\mid\cdot\,;\varphi_{\ell})$, a conditional of a THM that the hardware samples natively, and we optimize the parameters $\varphi=(\varphi_{1},\ldots,\varphi_{L})$ so that executing the model program reproduces the behavior of the target (Fig. 1).

More formally, the target DFG and the model DFG each define a probability distribution over trajectories $z_{0:L}$, respectively given by

$\displaystyle P(z_{0:L})\;=\;q_{0}(z_{0})\prod_{\ell=1}^{L}P_{\ell}(z_{\ell}\mid z_{\ell-1})\quad\text{(target)},$

(14)

$\displaystyle\tilde{P}_{\varphi}(z_{0:L})\;=\;q_{0}(z_{0})\prod_{\ell=1}^{L}\tilde{P}^{F}_{\ell}(z_{\ell}\mid z_{\ell-1};\varphi_{\ell})\quad\text{(model)}.$

(15)

We are normally interested in minimizing $D\big(P\,\big\|\,\tilde{P}_{\varphi}\big)$ for some distributional distance $D$. In the rest of this paper our distance of choice is usually the Kullback-Leibler (KL) divergence $D_{\mathrm{KL}}$ or the Total-Variation (TV) distance $\big\|\cdot\big\|_{\mathrm{TV}}$.

In some cases we might not care about the joint distribution of the entire trajectory, but might only be interested in the behavior of a “readout” $Y\coloneqq R(z_{0:L})$ for some function $R$. Namely, if we define $R_{\#}P(y)\coloneqq P(R^{-1}(y))$ to be the pushforward of $P$ under $R$ (where $R^{-1}$ stands for the pre-image of $R$), then we say our goal is to minimize $D\big(R_{\#}P\,\big\|\,R_{\#}\tilde{P}_{\varphi}\big)$. Even though it is often impossible to directly minimize $D\big(R_{\#}P\,\big\|\,R_{\#}\tilde{P}_{\varphi}\big)$, we later provide justification why our proposed methods are expected to bring down this objective indirectly.

We write $q_{\ell}$ and $\tilde{q}_{\ell}$ for the marginal distributions of the wire variable $z_{\ell}$ under the two laws. Throughout, a tilde marks quantities of the compiled model, while plain letters are used for the target.

Training proceeds in two stages. Variational compilation fits each kernel to its own target conditional, independently of all the others (§ III.1). Its main degree of freedom is the distribution of the inputs each kernel trains under (§ III.2), and standard kernels can be compiled once and reused across programs (§ III.3). REINFORCE post-training then trains all kernels jointly, against a single objective on the executed program (§ III.4). Both stages can run with the hardware itself in the loop, which absorbs part of the execution error into the trained parameters.

How closely must each kernel match its own target for the deployed program as a whole to be accurate? The section is organized around the key Eq. (17) below, which answers this by relating three levels of error: the error of any readout of the program (§ II.3), the error of its whole trajectory distribution, and the errors of its individual kernels. Let

$J_{\ell}(x;\varphi_{\ell})\;\coloneqq\;D_{\mathrm{KL}}\big(P_{\ell}(\cdot\mid x)\,\big\|\,\tilde{P}^{F}_{\ell}(\cdot\mid x;\varphi_{\ell})\big)$

(16)

measure the mismatch of kernel $\ell$ and its target at a single input $x$, and let $\varepsilon_{\ell}(\varphi_{\ell})\coloneqq\mathbb{E}_{x\sim q_{\ell-1}}[\,J_{\ell}(x;\varphi_{\ell})\,]$ be its average over the inputs the target program produces. Finally, let $\mu_{\ell}$ denote the distribution of the inputs under which kernel $\ell$ is trained and let $c_{\ell}\coloneqq\max_{x}\,q_{\ell-1}(x)/\mu_{\ell}(x)$ be the largest factor by which the target’s input marginal exceeds it. As derived in Appendix C, we obtain

$\underbrace{D_{\mathrm{KL}}\big(R_{\#}P\,\big\|\,R_{\#}\tilde{P}_{\varphi}\big)}_{\text{readout error}}\;\leq\;\underbrace{D_{\mathrm{KL}}\big(P\,\big\|\,\tilde{P}_{\varphi}\big)}_{\text{trajectory error}}\;=\;\sum_{\ell=1}^{L}\varepsilon_{\ell}(\varphi_{\ell})\;\leq\;\sum_{\ell=1}^{L}c_{\ell}\,\mathbb{E}_{x\sim\mu_{\ell}}\big[J_{\ell}(x;\varphi_{\ell})\big].$

(17)

The middle equality is the chain rule of the KL divergence: under the true input marginals, $\mu_{\ell}=q_{\ell-1}$, the trajectory error is the sum of the per-kernel errors. This sum is the variational-compilation objective (§ III.1). It splits over kernels, which is why we train each kernel independently, and it identifies the target input marginals as the canonical training distribution (§ III.2).

The right-most inequality bounds the per-kernel losses when a different measure is used for the input distribution (as opposed to $\mu_{\ell}=q_{\ell-1}$ in the middle). If the kernel is trained under a generic $\mu_{\ell}$, such as the uniform distribution, each per-kernel loss enters the bound inflated by the factor $c_{\ell}\geq 1$. Compiling under a generic input distribution therefore still controls the trajectory error, which makes it possible to compile standard kernels into reusable libraries before their target program is known (§ III.3), with $c_{\ell}$ quantifying the error incurred from compiling without access to information about the target.

On the left-most side is the data-processing inequality: full-trajectory training provably helps, even if the quantity we ultimately care about is the pushforward $R_{\#}\tilde{P}_{\varphi}$ of our model under some readout $R$. However, this bound can be loose, because errors from different kernels can cancel in the readout law while remaining fully visible at the trajectory level. No per-kernel objective can exploit such cancellations and this is where trajectory-level REINFORCE post-training comes into play (§ III.4).

Equation (17) shows that trajectory error grows at worst linearly in program depth. This cannot be improved in general, but it is often pessimistic. Applying the same kernel to two different input distributions can never increase the total-variation distance between them, and kernels that de-correlate inputs, such as the mixing dynamics of a sampler, shrink it at a geometric rate. For programs composed of such kernels, residuals injected early are washed out rather than accumulated, and the deployed error saturates at a depth-independent floor, the per-kernel residual amplified by the target’s relaxation time [64]. Appendix G.2 makes both regimes precise, and the meta-EBM demonstration of § IV.4 measures the floor against an exactly known target.

### III.1 Variational compilation

##### The thermodynamic kernel.

As explained in § II.1, clamping the input region of a THM and letting the remaining spins thermalize realizes a valid Markov kernel from inputs to outputs. We take this as our compilation primitive to execute target conditionals on thermodynamic hardware. Each kernel is realized by a region of the substrate hosting input spins $x$, hidden spins $w$, and output spins $y$, equipped with an energy $E_{\varphi}(x,w,y)$. The only requirement on $E_{\varphi}$ is that the substrate thermalizes $p_{\varphi}(s)\propto e^{-E_{\varphi}(s)}$ natively. It is convenient to collect the Boltzmann weight of the hidden spins into the affinity

$\psi_{\varphi}(x,y)\;\coloneqq\;\sum_{w}e^{-E_{\varphi}(x,w,y)},$

(18)

the unnormalized joint distribution over inputs and outputs. The thermodynamic kernel is the Markov kernel obtained by conditioning over an input $x$ and normalizing,

$\tilde{P}^{F}(y\mid x;\varphi)=\frac{\psi_{\varphi}(x,y)}{Z^{F}(x;\varphi)},\quad Z^{F}(x;\varphi)\coloneqq\sum_{y^{\prime}}\psi_{\varphi}(x,y^{\prime}).$

(19)

It is sampled by clamping $x$, Gibbs-sampling $(w,y)$, and reading out $y$. The same programming also exposes the backward conditional (6) under the swapped clamping pattern. However, compiling the forward leaves the backward undetermined, since rescaling the affinity by any function of the inputs alone changes $\tilde{P}^{B}$ while leaving $\tilde{P}^{F}$ untouched. Any use of the backward direction therefore involves an extra choice to fix this degree of freedom, developed in Appendix H.

##### The loss.

Variational compilation minimizes the trajectory-level KL divergence of (17),

$\mathcal{L}^{\mathrm{VC}}(\varphi)\;\coloneqq\;D_{\mathrm{KL}}\big(P\,\big\|\,\tilde{P}_{\varphi}\big)\;=\;\sum_{\ell=1}^{L}\varepsilon_{\ell}(\varphi_{\ell}).$

(20)

Each summand depends on the parameters of one kernel only, so the kernels are trained independently of one another, in parallel. Factors that recur in the program may share one set of parameters, whose gradient contributions then accumulate across occurrences. Minimizing $\varepsilon_{\ell}$ is equivalent to maximizing log likelihood,

$\min_{\varphi_{\ell}}\;\mathbb{E}_{x\sim q_{\ell-1}}\,\mathbb{E}_{y\sim P_{\ell}(\cdot\mid x)}\big[-\log\tilde{P}^{F}_{\ell}(y\mid x;\varphi_{\ell})\big].$

(21)

##### The gradient.

Differentiating (21) gives

$\nabla_{\varphi_{\ell}}\varepsilon_{\ell}=\mathbb{E}_{x\sim q_{\ell-1}}\,\mathbb{E}_{y\sim P_{\ell}(\cdot\mid x)}\big[{-\nabla_{\varphi_{\ell}}\log\tilde{P}^{F}_{\ell}(y\mid x;\varphi_{\ell})}\big].$

(22)

In (22), the expectations are taken with respect to the target only, which supplies the input $x$ and the output $y$. Knowledge about the target determines how they are evaluated. The integrand is a function of the model only, and the structure of the model determines how it is computed. We note that we can have the same kernel applied many times in the same directed factor graph. This is enforced through weight sharing. For example if we were to specify that $P_{\ell_{1}},P_{\ell_{2}},P_{\ell_{3}}$ are the same kernel then we enforce weight sharing $\varphi_{\ell_{1}}=\varphi_{\ell_{2}}=\varphi_{\ell_{3}}$ and so in taking the gradient we would get a sum of terms with contributions coming from the same kernel appearing at different places in the DFG.

##### Target specification.

The target kernel may be specified in three ways, ordered by decreasing access:

1. (a)

Explicit conditional. $P_{\ell}(y\mid x)$ is available in closed form and its output space is small enough to enumerate. The expectations in (22) are then computed exactly, as weighted sums. A Trotter gate given as a small stochastic matrix, as in § IV.1, is of this kind.
2. (b)

Conditional sampler. We cannot enumerate the probabilities $P_{\ell}(y\mid x)$, but we can draw $y\sim P_{\ell}(\cdot\mid x)$ at any prescribed input $x$. The expectations are estimated by Monte Carlo.
3. (c)

Trajectory data. We possess recorded trajectories $z_{0:L}\sim P$ but cannot query the kernels at inputs of our choosing. This is the case when a dataset is available, e.g., learning the transition kernel of an observed system from its history, with many (yesterday, today) pairs and no way to re-run yesterday. The market simulator of § IV.3 fits in this category. The data supply pairs $(x,y)=(z_{\ell-1},z_{\ell})$ from the joint distribution $q_{\ell-1}(x)\,P_{\ell}(y\mid x)$, on which both expectations are estimated.

For the purpose of computing the gradient (22), cases (b) and (c) coincide. Both supply input–output pairs from the same joint, and the estimator does not care whether a pair was drawn on demand or read from a dataset. The difference between them reappears in § III.2, where case (c) fixes the input distribution, which rules out model-context matching.

##### Model structure.

On the model side there are two possibilities.

1. (1)

Tractable kernel. $\tilde{P}^{F}_{\ell}(y\mid x;\varphi_{\ell})$ is an explicitly computable, differentiable function of $\varphi_{\ell}$, and the integrand of (22) is evaluated exactly by automatic differentiation. Compilation is then ordinary deterministic optimization, with no sampling on the model side. Tractability reaches much further than few-spin kernels. Enumerating the output spins costs $2^{n_{\mathrm{out}}}$ terms, and hidden spins need not be enumerated at all when they can be summed out analytically, which is possible in closed form whenever they form an independent set. The analytic thermodynamic kernel (ATK, Appendix F) generalizes this approach. In some cases the fit is itself closed-form, requiring no gradient descent at all (Appendix E).
2. (2)

Intractable kernel. If the kernel is too large to explicitly compute, the gradient is estimated by sampling the kernel itself. Differentiating $\log\tilde{P}^{F}_{\ell}$ through (18) and (19) turns the integrand of (22) into a difference of two expectations (Appendix D),

$-\nabla_{\varphi}\log\tilde{P}^{F}(y\mid x;\varphi)\;=\;\mathbb{E}_{(w,y^{\prime})\sim p_{\varphi}(\cdot,\,\cdot\mid x)}\big[\Phi_{\varphi}(x,w,y^{\prime})\big]\\
\;-\;\mathbb{E}_{w\sim p_{\varphi}(\cdot\mid x,y)}\big[\Phi_{\varphi}(x,w,y)\big],$

(23)

where $\Phi_{\varphi}\coloneqq-\nabla_{\varphi}E_{\varphi}$ is the vector of the THM’s couplings $J_{e}$ for each hyperedge, one spin product $\prod_{i\in e}s_{i}$ per hyperedge $e$ and one spin value $s_{i}$ per spin, read directly off a spin configuration. Both terms are expectations of $\Phi_{\varphi}$ under thermalizations of the kernel, each estimated by a Gibbs run of $K$ sweeps on the substrate or its simulator, and the two runs differ only in the role each group of spins plays. The input spins are clamped (to $x$) in both, the hidden spins thermalize freely in both, and the output spins thermalize freely in the first term (the negative phase) but are clamped to the target’s sample $y$ in the second (the positive phase). This is the contrastive-divergence estimator of Boltzmann-machine learning [2, 41, 14], in conditional form. Its bias is governed by the mixing time of the clamped kernel, which grows as training sharpens the kernel, the mixing–expressivity tradeoff (MET) [45]. The adaptive correlation penalty of Ref. [45] bounds the mixing time throughout training and keeps the estimator reliable.

Appendix D assembles the concrete loss and gradient estimator in each of the possible combinations of target specification and model structure, and collects further considerations on the compilation objective.

##### Sources of residual.

Independently of the method used for computing the gradient, compilation ends with each kernel matching its target only up to a residual $J_{\ell}(\cdot\,;\hat{\varphi}_{\ell})$. Figure 4 separates the three sources that contribute to it: the hypothesis-class limitation set by the substrate’s topology, the hidden-spin count, and the coupling caps; the optimization residual of finite gradient tolerance; and, in the intractable case, the sampling bias of unmixed phases.

##### Error accumulation.

The per-kernel residual is what the composed program accumulates, and for that accounting it is convenient to pass from the relative entropy $J_{\ell}$ in which we compile to total variation, in which Markov kernels are non-expansive. The per-kernel discrepancy is measured by

$\eta_{\ell}\;=\;\sup_{x}\big\|\hat{P}_{\ell}(\cdot\mid x)-P_{\ell}(\cdot\mid x)\big\|_{\mathrm{TV}},$

(24)

the worst-case total-variation error of the deployed conditional $\hat{P}_{\ell}$ against its target, and the accumulated error by the discrepancy $\hat{\delta}_{\ell}=\|\hat{q}_{\ell}-q_{\ell}\|_{\mathrm{TV}}$ between the marginals of the deployed and target programs at wire $\ell$. REINFORCE post-training (§ III.4) attacks this accumulation directly. A large class of targets, however, is error-robust before any mitigation. This robustness is measured in terms of the contraction coefficient $\rho(P_{\ell})$ of each kernel, which satisfies

$\big\|P_{\ell}\,(p-q)\big\|_{\mathrm{TV}}\;\leq\;\rho(P_{\ell})\,\|p-q\|_{\mathrm{TV}}$

(25)

for any pair $p,q$ of input distributions. When this coefficient is small, inherited error is washed out geometrically rather than passed along, and $\hat{\delta}_{\ell}$ saturates at the depth-independent floor of Eq. (73), the per-kernel residual amplified by the target’s relaxation time, instead of accumulating indefinitely. Rapidly mixing MCMC chains are the canonical case; the meta-EBM demonstration of § IV.4 compiles exactly such a target and measures its floor against this prediction.

 

Figure 4: Expressivity hierarchy and the three sources of compilation residual. Each hypothesis class (the set of forward conditionals the kernel can realize at a fixed hidden-spin count $n_{h}$ and topology) is nested inside the next. The example target $P_{\ell}$ lies outside the $n_{h}{=}0$ and $n_{h}{=}1$ classes. The achieved parameter $\hat{\varphi}$ has three sources of residual errors (§ III.1). The optimization residual is the gap from $\hat{\varphi}$ to the true in-class minimizer $\varphi^{\ast}$. The hypothesis-class limitation lower-bounds the attainable accuracy $\epsilon_{1}$, it is the irreducible gap from $\varphi^{\ast}$ to the target, fixed by $n_{h}$, topology, and the coupling and bias caps. The sampling bias of unmixed phases displaces the achieved point within the class.

### III.2 Context-matching input distributions

The expectation over inputs in the gradient (22) is independent of the underlying input distribution $\mu_{\ell}$ under which a kernel is trained. This is a degree of freedom of variational compilation, and the error accounting in (17) shows its cost. If every kernel matched its target exactly, the input distribution would not matter. Any $\mu_{\ell}$ with full support finds the same optimum. However, with the constraints in parameters and topology imposed by realistic hardware architectures, the ability of a kernel to express a given target may be limited. In this case, the input distribution determines how a kernel’s parameters are optimized to spend their limited accuracy.

The error a kernel contributes to the deployed circuit is its error on the inputs the deployed circuit actually feeds it, and those are distributed as $\tilde{q}_{\ell-1}$, not $q_{\ell-1}$: upstream residuals drift the input stream away from the target’s, most sharply by leaking probability onto inputs the target never produces, where a kernel trained under target inputs was free to be arbitrarily wrong. (The conservation leakage in the random-walk demonstration of § IV.1 is exactly this failure mode).

There are three possible choices for $\mu_{\ell}$:

1. (i)

target inputs, $\mu_{\ell}=q_{\ell-1}$: the weights of the exact decomposition in (17), under which the sum of per-kernel losses is the trajectory error. This is the default;
2. (ii)

model inputs, $\mu_{\ell}=\tilde{q}_{\ell-1}$: each kernel is trained under the input marginal it receives inside the compiled circuit. These differ from the target input by the accumulated error over the preceding kernels;
3. (iii)

generic inputs, e.g., uniform: agnostic to the context of the rest of the program. This is justified when the destination program is not yet known (§ III.3).

Re-optimizing an already-compiled kernel under the first two is called target-context matching (target-CM) and model-context matching (model-CM), respectively.

##### target-context.

In case of (c) Trajectory data, the data supply pairs whose inputs are already distributed as $q_{\ell-1}$, the distribution already matches the context and no other choice of $\mu_{\ell}$ can improve the KL bound of (17). In the cases of (a) explicit conditional and (b) conditional sampler, inputs for the re-optimization of the kernels are drawn from the target conditional. In principle these can be produced by rolling the target program forward, which would seem to make per-kernel training cost grow with depth. However, training already materializes samples of that kernel’s target output so target rollouts accumulate as a by-product of training itself. Appendix G gives training schedules that exploit this, together with their guarantees.

##### model-context.

Model inputs weight each input by how often the deployed circuit visits it. Appendix G makes the comparison precise: target inputs already guarantee that per-kernel residuals are never amplified in propagation, but the depth-independent floor at which the error of a contracting program settles is set by the error each kernel injects on the inputs it receives, and only model inputs control that quantity. Model-context matching requires querying the target conditional at model-generated inputs, so it is available in cases (a) explicit conditional and (b) conditional sampler only. In case (c) trajectory data it is ruled out entirely, and trajectory-level REINFORCE (§ III.4) remains the only stage that trains the program under the inputs it produces. This is the situation of the market simulator of § IV.3. The inputs themselves are produced by rolling out the compiled circuit, on the hardware if available, in which case they carry the upstream execution error too and the re-optimization trains against it as well.

To improve performance of the compiled kernels, one would train under target inputs from the start: in case (c) trajectory data they are automatic and in cases (a) explicit conditional and (b) conditional sampler they are free. Optionally, switch to model inputs late in training, for two reasons. Early on, residuals are dominated by optimization slack rather than by capacity, so the two objectives barely differ where it matters. Also, the model-input objective moves whenever upstream kernels update, so chasing it from the start spends capacity on input distributions that will not survive training. Generic inputs enter only through pre-compiled libraries, repaired by context matching after placement (§ III.3). REINFORCE post-training comes last (§ III.4). The random-walk demonstration of § IV.1 deliberately runs the full pipeline (generic inputs, then model-CM, then REINFORCE) to expose how much the input distribution alone matters. Whenever possible, however, one should always aim to train using target inputs.

### III.3 Pre-compiled kernel libraries

A target conditional that recurs across applications, such as the stochastic gates in torx’s PSC library [84] or a conditional that is particularly common across stochastic programs, can be compiled once and reused. In order to do so, one would compile such targets under a generic input distribution $\mu_{\ell}$, such as the uniform one. The rightmost bound of (17) guarantees that after placement into a specific program, the kernel’s contribution to the trajectory error is at most $c_{\ell}\,\mathbb{E}_{x\sim\mu_{\ell}}[J_{\ell}(x;\varphi_{\ell})]$, where for uniform $\mu_{\ell}$ on $n_{\mathrm{in}}$ input spins $c_{\ell}=2^{n_{\mathrm{in}}}\max_{x}q_{\ell-1}(x)$. Context matching after placement of the kernel within the DAG representing a stochastic program can repair the mismatch by re-allocating the kernel’s capacity towards inputs that are more relevant in the context of the program it belongs to. Which kernels merit a library, and whether generic input distributions other than uniform transfer better across applications, we leave as future work. Pre-compiled gate sets play an analogous role in quantum computing, where quantum programs are generally constructed out of known basic gates.

### III.4 Trajectory-level post-training via REINFORCE gradient

The training stages in § III.1–§ III.3 focused on matching each kernel against its target conditional, discarding the context from the DFG they are embedded in. Therefore, the trajectory error such training can reach is bounded below by the sum $\sum_{\ell}\varepsilon_{\ell}$ of per-kernel residuals in (17). Trajectory-level REINFORCE instead cares only about how well the readout (so only a subset of the DFG’s variables) satisfies a given objective. Training uses all compiled kernels jointly against a single global objective, which optimizes the entire program rather than individual kernels. Each thermodynamic kernel then receives the outputs of its ancestors and can be driven to compensate for the errors therein. We obtain such a joint training rule from the REINFORCE, or score-function, gradient [86, 36], which only requires the ability to sample from each compiled kernel and to evaluate a scalar objective, and does not require a gradient propagated through the discrete samples.

The model program is executed forward as in (15), $z_{0:L}\sim\tilde{P}_{\varphi}$, giving the loss

$\mathcal{L}^{\mathrm{RF}}(\varphi_{1},\ldots,\varphi_{L})\;=\;\mathbb{E}_{z_{0:L}\sim\tilde{P}_{\varphi}}\big[F(z_{1:L})\big].$

(26)

$F$ need not depend on every variable, it can be, and often is, a function of the terminal $z_{L}$ value.

Let $\Phi_{\varphi_{\ell}}=-\nabla_{\varphi_{\ell}}E_{\varphi_{\ell}}$ be factor $\ell$’s vector of sufficient statistics, as in (23), evaluated at the factor’s clamped input $z_{\ell-1}$ and at the hidden and output spins $(w_{\ell},z_{\ell})$ it samples. Applying the score-function identity factor-by-factor gives

$\nabla_{\varphi_{\ell}}\mathcal{L}^{\mathrm{RF}}=\mathbb{E}\bigg[F(z_{1:L})\Big(\Phi_{\varphi_{\ell}}(z_{\ell-1},w_{\ell},z_{\ell})\\[2.84526pt]
-\mathbb{E}_{(w^{\prime},y^{\prime})\sim p_{\varphi_{\ell}}(\cdot,\,\cdot\mid z_{\ell-1})}\big[\Phi_{\varphi_{\ell}}(z_{\ell-1},w^{\prime},y^{\prime})\big]\Big)\bigg],$

(27)

where the outer expectation is over executions of the model program, with each factor’s hidden spins $w_{\ell}$ recorded alongside its output, and the inner expectation is conditional on the sampled parent $z_{\ell-1}$. Appendix I gives an unbiased estimator of (27) that costs only one extra “reference” sample per factor, and explains several important details to be mindful of when using this method in practice. Just like variational compilation, the only model-side information that REINFORCE requires are the spin products $\Phi$ computed from thermalized states. However, unlike contrastive divergence (which is one way of executing VC), which needs the two clamping patterns to compute the gradient (known as the positive and the negative phase), REINFORCE only requires inputs to be clamped with all hidden and output nodes being free (just like the negative phase of CD).

What should $F$ be? If $F$ is held fixed while $\varphi$ varies, the minimizer of $\mathcal{L}^{\mathrm{RF}}$ drives $\tilde{P}_{\varphi}$ onto $\arg\min F$, collapsing it to a trivial distribution. A useful $F$ must therefore stand in for a distributional objective, and converting a distributional target into a per-sample reward is a standard problem in generative modeling. There are two routes. The first is adversarial: take $F=D_{\phi}$, the score of a discriminator with parameters $\phi$ trained against the program’s own samples, as in a generative adversarial network (GAN) [38, 4]; the min–max game between the compiled program and the discriminator turns the per-sample score into a distributional distance, the natural choice when the target is a high-dimensional distribution available only through data. The second applies when the quantity of interest is a differentiable functional of a readout law. For the squared error $\mathcal{D}(\varphi)=\lVert m_{\varphi}-t\rVert^{2}$ between a vector of readout statistics $m_{\varphi}=\mathbb{E}_{z_{0:L}\sim\tilde{P}_{\varphi}}[f(z_{L})]$ and a target value $t$, the chain rule supplies the effective per-sample reward

$F_{\mathrm{eff}}(z_{L})\;=\;2\sum_{i}\big(m_{\varphi,i}-t_{i}\big)\,f_{i}(z_{L}),$

(28)

with $m_{\varphi}$ estimated by the minibatch mean and held fixed under differentiation (a stop-gradient): REINFORCE run with the reward (28) descends $\mathcal{D}$ exactly (Appendix I). The biased-random-walk benchmark of § IV.1 follows this route, Eqs. (35) and (28), as does the post-training of the market simulator (§ IV.3).

If this rule can train the whole program jointly, why compile and context-match each kernel first? Because the score-function gradient can have very high variance. Equation (27) uses only the scalar value $F(z_{1:L})$, not the gradient of $F$, and only at the samples the model itself draws. If those samples lie where $F$ is uninformative, say at uniformly low reward, the gradient carries almost no signal. REINFORCE becomes effective only once the model is already good enough that its samples reach the region where $F$ discriminates, and supplying a good starting model is exactly what variational compilation and context matching are for.

This division of labor, a cheap local objective to bring the model up to competence followed by a global reward to refine it, is also the recipe behind much of the recent leap in large language models, where the second stage is reinforcement learning from human feedback (RLHF) [19, 81, 68]. The resemblance is structural: a language model generating a sequence is a chain of weight-tied conditional samplers (a DFG in the sense of § II.3) pre-trained on next-token prediction, a local objective in which every position is supervised by its own target, the role per-kernel compilation plays here; RLHF then optimizes a reward defined on the whole sequence, which no per-token target can express, and it works only because pre-training has already made the samples good enough for that reward to be informative. Trajectory-level REINFORCE is the counterpart of that post-training step for compiled stochastic programs, and the market simulator of § IV.3 realizes the full recipe on a compiled program of the same shape: a weight-tied kernel applied day after day, compiled from recorded pairs and then post-trained with a reward on whole rollouts.

## IV Demonstrations

This section demonstrates the framework on a variety of examples that highlight different capabilities available when executing stochastic programs on thermodynamic hardware. The biased random walk of § IV.1 shows the compilation and error mitigation methods. The birth–death process of § IV.2 compiles an interacting particle system to analytic thermodynamic kernels. The market simulator of § IV.3 learns the transition kernel of a panel of financial time series from recorded data alone, an example of a target where only trajectory data is available, and post-trains the compiled program with trajectory-level REINFORCE. The meta-EBM of § IV.4 samples a non-native three-body Ising energy by variationally compiling its Gibbs conditionals. The Gaussian stochastic circuit of § IV.5 compiles a hierarchical Gaussian model in closed form and runs a measurement-selection loop on it. All our experiments are executed using the thrml Python library with THMs simulating realistic hardware by matching the topology of the Z1 thermodynamic computer and, except where noted, the hardware caps $|J|\leq J_{\mathrm{max}}$, $|h|\leq h_{\mathrm{max}}$. We will describe the underlying representation of each of our examples as a directed factor graph, write out the kernels we are compiling and which method was used for training.

### IV.1 Biased random walk

(a) 

(b) 

(c) 

Figure 5: Error mitigation on the $5\times 5$ biased random walk. A single particle starts at site $(0,0)$ and evolves under the Trotterized biased-walk circuit of Eq. (33) ($M=10$ macro steps, $\delta t=0.05$, $\gamma=2$), compiled per gate into atomic kernels with $n_{h}=1$. All panels compare the analytic CTMC, the compiled-only chain, the chain after model-context matching (§ III.2), and the chain after trajectory-level REINFORCE on top of context matching (§ III.4); markers (circle/square/triangle) are shared across panels. (a) Total occupancy mass $\mathbb{E}[\sum_{i}z_{i}]$ versus time. The CTMC conserves particle number (flat at $1$) while the compiled chain experiences leakage out of the single-particle sector. (b) Half-$\ell_{1}$ occupancy error between the per-site occupancy and the CTMC marginal (log scale) versus time; the error falls by nearly two orders of magnitude across the pipeline. (c) Final-time per-site occupancy of each chain against the CTMC reference, one point per site. Conservation leakage appears as the compiled-only points fanning above the diagonal, context matching and REINFORCE collapse them onto it. 

Consider the stochastic dynamics of a single particle hopping on a graph $\mathcal{G}=(\mathcal{V},\mathcal{E})$, where the vertices $\mathcal{V}$ are the possible locations of the particle and the edges $\mathcal{E}$ the transport links between vertices. For our example we will take the graph to be an $L\times L$ two-dimensional torus. The occupation probabilities $p_{i}(t)$ with $i\in\mathcal{V}$ evolve under the master equation,

$\frac{dp_{j}}{dt}\;=\;\sum_{i}Q_{ji}\,p_{i},$

(29)

with solution $p(t)=e^{Qt}p(0)$ where $Q$ is the generator of this continuous-time Markov chain (CTMC). For the random walk, $Q_{ji}$ is the rate from source site $i$ to destination site $j$,

$Q_{ji}\;=\;\gamma\,\sigma(a_{j}-a_{i})\,\mathbbm{1}_{\{(i,j)\in\mathcal{E}\}},\quad Q_{ii}\;=\;-\!\sum_{j\neq i}Q_{ji},$

(30)

with $\sigma(u)=1/(1+e^{-u})$ the logistic function, $a_{i}$ a per-site logit, and $\gamma$ the overall transition rate. Detailed balance with respect to $\pi_{i}\propto e^{a_{i}}$ holds so the walk converges to the stationary state, $\pi_{i}=e^{a_{i}}/\sum_{k}e^{a_{k}}$.

One can rewrite the solution of the master equation (29) by discretizing time into $M$ steps of size $\delta t=t/M$,

$p(t)\;=\;e^{Qt}\,p(0)\;=\;\bigl(e^{Q\delta t}\bigr)^{M}p(0),$

(31)

the single-step propagator $e^{Q\delta t}$ is a stochastic matrix and the dynamics is now a discrete-time Markov chain on $\mathcal{V}$. The propagator is, however, a dense $|\mathcal{V}|\times|\mathcal{V}|$ matrix that couples all sites at once and does not correspond to a local operation. Locality enters through the generator, each rate in (30) involves a single edge, so $Q$ decomposes as a sum of two-site terms $Q=\sum_{(i,j)\in\mathcal{E}}Q_{(i,j)}$, with each $Q_{(i,j)}$ acting only on the occupancies of the two sites it connects. Trotterization [83] exploits this decomposition to approximate the single-step propagator by a product of local factors,

$e^{Q\delta t}\;\approx\;\prod_{\mathcal{A}}e^{Q_{\mathcal{A}}\delta t},\qquad Q_{\mathcal{A}}=\sum_{(i,j)\in\mathcal{A}}Q_{(i,j)},$

(32)

where the edges are partitioned into color classes $\mathcal{A}_{1},\ldots,\mathcal{A}_{c}$, shown in Figure 6, such that no two edges in a class share a vertex. Within a class the two-site factors act on disjoint pairs and commute, so each $e^{Q_{\mathcal{A}}\delta t}$ is an exact product of two-site gates applied in parallel, and the only error in (32) is the $O(\delta t^{2})$ per-step Trotter error from the non-commutativity of different classes, accumulating to $O(t\,\delta t)$ over the trajectory.

Figure 6: Biased-random-walk circuit on the $5\times 5$ torus over one macro Trotter step. Each tilted slice is one Trotter sub-step, the three horizontal families $H_{1}$, $H_{2}$, $H_{3}$ followed by the three vertical families $V_{1}$, $V_{2}$, $V_{3}$ with arrows marking the PAsymSwap gates active in that sub-step. Arrow color encodes the swap bias $|2\sigma(\Delta a)-1|$. The periodic classes $H_{3}$ and $V_{3}$ are drawn as split arrows at the boundary.

For small $\delta t$ the Trotter factor $e^{Q_{(i,j)}\delta t}$ can be expanded as $e^{Q_{(i,j)}\delta t}=I+Q_{(i,j)}\delta t+O(\delta t^{2})$, identity plus the rates $Q_{(i,j)}$. Therefore, to first order in $\delta t$ we can write each Trotter factor as a $4\times 4$ stochastic matrix acting on the occupation of adjacent vertices, assuming one-hot encoding for the state. Particle conservation makes $00$ and $11$ fixed, and the biased hop lives in the middle block. We take this stochastic matrix as the target conditional

$\displaystyle P_{(i,j)}=\begin{pmatrix}1&0&0&0\\
0&1-p_{ji}&p_{ij}&0\\
0&p_{ji}&1-p_{ij}&0\\
0&0&0&1\end{pmatrix},$

(33)

with the hop probabilities

$p_{ij}\;=\;\gamma\,\sigma(a_{j}-a_{i})\,\delta t.$

(34)

This is the asymmetric stochastic swap gate PAsymSwap in the torx library [84]. Each PAsymSwap is variationally compiled into a thermodynamic kernel with $n_{\mathrm{in}}=n_{\mathrm{out}}=2$ and $n_{h}=1$. In this case, the median compiled total variation distance for the PAsymSwap gates is 0.096.

The overall directed factor graph representation for a random walk of duration $t$ is then a chain of $\ell=1,\dots,M$ color class kernels $P_{\ell}=\prod_{\mathcal{A}}\prod_{(i,j)\in\mathcal{A}}P_{(i,j)}$, each factor $\ell$ involves a product over all the edges of the lattice, grouped by their corresponding color. We note that applying $P_{(i,j)}$ is an approximation to the dynamics of the random walk for time $\delta t$, with an error coming from the non-commutativity and another from the approximation in (33). Each kernel $P_{i}$ takes in as input the value of the vertices adjacent to edge $e_{i}$ and outputs their updated values. We write the compiled DFG as $\tilde{P}^{\mathrm{DFG}}=\tilde{P}_{1}^{F}\tilde{P}_{2}^{F}\cdots\tilde{P}_{M}^{F}$. The kernels $\tilde{P}^{F}_{(i,j)}(y\mid x;\varphi_{i})$ are parametrized by $\varphi$ and trained under a uniform input distribution with loss,

$\displaystyle\mathcal{L}^{VC}(\varphi)=\mathbb{E}_{x\sim\mu}\left[D_{KL}\left(P_{(i,j)}(\cdot\mid x)\mid\mid\tilde{P}^{F}_{(i,j)}(\cdot\mid x;\varphi)\right)\right],$

where $\mu$ is the uniform distribution over the $2$ input bits. The example is small enough that we take gradients explicitly and train with gradient descent as in the case of a tractable kernel.

We then apply model-context matching to the compiled circuit and re-optimize each gate under the input marginal it receives when the compiled circuit itself is rolled out. These input marginals are highly non-uniform: gates near the initial site see most of their mass in the one-particle sector, while gates far from the initial site see almost exclusively the $(0,0)$ input configuration. Model-context matching re-allocates each gate’s limited capacity towards the inputs that matter most, the ones the deployed circuit actually visits. On top of the model-context-matched circuit we run trajectory-level REINFORCE (§ III.4) on the endpoint occupancies: the objective is the squared error between the final-time per-site occupancy $m_{\varphi,i}=\mathbb{E}[\,(z_{L})_{i}\,]$ and the analytical CTMC marginal $m^{\star}_{i}=(e^{QT}p(0))_{i}$,

$\mathcal{L}^{\mathrm{RF}}_{\mathrm{rw}}(\varphi)\;=\;\sum_{i}\bigl(m_{\varphi,i}-m^{\star}_{i}\bigr)^{2},$

(35)

optimized with the effective per-sample reward (28), here with $f_{i}(z_{L})=(z_{L})_{i}$ and $t=m^{\star}$.

For the experiment we take a square lattice of side $L=5$ and the logits, $a_{i}=2\sin\left[2\pi\left(\frac{2x_{i}+y_{i}}{L}+0.2\right)\right]+0.75\cos\left[2\pi\left(\frac{x_{i}-2y_{i}}{L}-0.4\right)\right]$, where $x_{i},y_{i}\in[0,\cdots,L-1]$ are the horizontal and vertical coordinates of each site, respectively. Two errors accumulate over the $6M=60$-layer trajectory. The Trotter error is $O(t\,\delta t)$ from the non-commutativity of edge factors, present in the analytical target circuit itself. On top of that, every gate carries a compilation residual that sums across paths, accounted for by the trajectory-KL identity (52). For capped finite-energy kernels, the dominant artifact is single-particle conservation leakage. The compiled gate conditionals assign small non-zero probability to transitions outside the one-particle sector, and over many layers the realized marginal accumulates multi-particle support.

Figure 5 compares the analytical CTMC, the compiled-only chain, the context-matched chain, and the chain after REINFORCE on top of context matching, on a $5\times 5$ torus with $M=10$ macro steps. Reported results are measured over $4096$ chains, with each compiled layer sampled after $K=30$ block-Gibbs sweeps. We quantify the quality of the results with three diagnostics: the total occupancy mass, the final-time half-$\ell_{1}$ occupancy error $\tfrac{1}{2}\sum_{i}|m_{\varphi,i}-m_{\mathrm{CTMC},i}|$, and the final-time per-site occupancy scatter. The compiled marginals systematically over-shoot the CTMC at distant sites and under-shoot near the initial site, the signature of accumulated conservation leakage. Stacking context matching and REINFORCE reduces the final-time half-$\ell_{1}$ occupancy error from $5.64$ (compiled-only) to $0.30$ (context matched) to $0.08$ (context matched $+$ REINFORCE), nearly two orders of magnitude. This quantity coincides with the total variation between site-occupancy distributions when particle number is conserved, but under leakage it is bounded below by half the mass discrepancy, $\tfrac{1}{2}\,\big|\mathbb{E}[\sum_{i}(z_{L})_{i}]-1\big|$. The compiled-only occupancies exceed the CTMC marginal at every site (Fig. 5 c), so the error $5.6=(12.2-1)/2$ is a pure conservation leak, half the excess mass of panel (a), and the error mitigation techniques are vital in recovering expectation values near the ideal ones.

 

Figure 7: Local probabilistic updates in the predator-prey ecosystem of Subsection IV.2. Two species, rabbits and foxes, are initially concentrated in the center of a two-dimensional grid. The ecosystem evolves as the species interact and diffuse across the environment through local stochastic updates. (7) The on-site reaction process (36) takes place at each site once per time-step, updating the occupancy $(r,f)$. (7) The two-site migration process (37) is executed several times per site per time-step. (7) In this scheme the two-site migrations proceed for each species independently in parallel across each of four dimer tilings, N, E, S, W. The animals carry out the whole process depicted in (7) twice per time-step.

### IV.2 Birth-death Process

We detail a particular local interacting particle system with rich dynamics and compile its forward conditional distributions to the Analytic Thermodynamic Kernels of Appendix F.

Consider a finite, two-dimensional grid on a torus, on which the vertices support a finite carrying capacity $C$ of each of two species: rabbits and foxes. Each time-step, there is an on-site reaction process in which a rabbit has some chance to reproduce and some chance to be eaten by a fox, while a fox has some chance to starve and some chance to reproduce in the event that it ate a rabbit. Then there is a diffusion-like process, in which each animal crosses to a neighboring site on the grid with minute probability $p$. This is effected in a series of two-site migrations tiled across the grid, multiple times per time-step<sup>2</sup><sup>2</sup> 2 We are here describing a Trotter discretization of continuous-time diffusion, but the continuous-time process is incidental and unconsidered.. Transitions that would otherwise increment a site beyond its carrying capacity are stipulated to simply not occur<sup>3</sup><sup>3</sup> 3 This simplifies the eschatology.. A diagram representing the local conditional probabilistic updates that this ecosystem comprises may be found in Figure 7.

This model has two absorbing states. In the absence of foxes, since rabbits do not starve, any number of rabbits will eventually reproduce to fill the ecosystem. If rabbits are scarce and there are many foxes who consume them at a fast rate, then the rabbits will go extinct and the foxes will follow as they all starve. The predation rate $d_{p}$ that parametrizes the likelihood of the on-site $(r,f)\to(r-1,f+1)$ and $(r,f)\to(r-1,f)$ processes determines the statistical proportion of these eventualities for a given initial state.

As the conditional distributions in question are given analytically and supported on small state spaces (we take $C=15$) we can minimize the objective (20) with gradient descent by choosing a small thermodynamic kernel and evaluating its marginal distribution in closed form. Kernels with only four and eight visible nodes are capable of reproducing the conditional distributions of the migration and reaction processes respectively to a worst-case total variation distance of $\sim 0.01$. The Z1-topology kernels to which we compile the conditional distributions of this ecological model appear in Figure 16.

The forward conditionals are best understood through the diagrams provided in Figure 7, augmented by the understanding that events which would otherwise populate a site with a greater number of animals than it has capacity resolve uneventfully: animals stay put rather than dying from overcrowding. We keep all parameters fixed save $d_{p}\in\{4,\ldots,12\}.$ The only other parameters of note are capacity $C=15$ and ecosystem size $L=16.$ Remaining parameter values are incidental and collected in Table 1.

The forward conditional of the on-site birth-death process is

$P_{\mathrm{reaction}}(r^{\prime},f^{\prime}\mid r,f)=\frac{1}{B}\begin{cases}b_{r}\,r\,\mathbf{1}\!\left\{r<C\right\}&\underset{\text{rabbit birth}}{(r^{\prime},f^{\prime})=(r+1,\,f)},\\[4.0pt]
m_{f}\,f&\underset{\text{fox death}}{(r^{\prime},f^{\prime})=(r,\,f-1)},\\[4.0pt]
d_{p}\,\eta\,\mathbf{1}\!\left\{r\geq 1,\,f\geq 1,\,f<C\right\}&\underset{\text{fertile predation}}{(r^{\prime},f^{\prime})=(r-1,\,f+1)},\\[4.0pt]
d_{p}\,\mathbf{1}\!\left\{r\geq 1,\,f\geq 1\right\}\bigl(1-\eta\,\mathbf{1}\!\left\{f<C\right\}\bigr)&\underset{\text{sterile predation}}{(r^{\prime},f^{\prime})=(r-1,\,f)},\\[4.0pt]
0&\text{otherwise.}\end{cases}$

(36)

where

$B=b_{r}\,r\,\mathbf{1}\!\left\{r<C\right\}+d_{p}\,\mathbf{1}\!\left\{r\geq 1,\,f\geq 1\right\}+m_{f}\,f.$

and $P_{\mathrm{reaction}}(r^{\prime},f^{\prime}\mid r,f)=\mathbf{1}\!\left\{(r^{\prime},f^{\prime})=(r,f)\right\}$ for $B=0$. We specify the forward conditional of the migration process as follows. Rabbits ($n=r$) and foxes ($n=f$) migrate independently, with directional migration proposals between sites $i$ and $j$

$D=n_{i\to j}-n_{j\to i}$

where $n_{i\to j}\sim\operatorname{Bin}(n_{i},p)$ and $n_{j\to i}\sim\operatorname{Bin}(n_{j},p)$ are independent. The capacity-constrained net change realized in light of the proposal’s effect on the present occupants is

$\Delta n=\min\{\max\{D,n_{i}-C\},C-n_{j}\}$

(37)

which implicitly defines the forward conditional $P_{\mathrm{migration}}(\Delta n|n_{i},n_{j}).$

| Symbol | Quantity | Value |
| --- | --- | --- |
| $L$ | lattice size ($L\times L$ torus) | $16$ |
| $C$ | per-species site capacity | $15$ |
| $p$ | migration probability | $0.05$ |
| $b_{r}$ | rabbit birth rate | $1.0$ |
| $d_{p}$ | predation rate | $\{4,\dots,12\}$ |
| $\eta$ | fertility rate | $0.5$ |
| $m_{f}$ | fox death rate | $0.5$ |

Table 1: Parameter values for forward conditionals (36) and (37)

Figure 8: Mean population dynamics across 1000 simulations of the predator-prey ecosystem model. Rabbit population is shown in blue and foxes in orange. The legend at the top of the plot indicates the value of $d_{p}$ chosen for the reaction process (36). REINFORCE training was carried out only over the time-span shown in gray. Heavy lines in the plots of relative error represent the average over all values of $d_{p}$; individual relative errors are plotted as dashed lines.

In Figure 8 we show averaged population dynamics characteristic of metastable cohabitation evident in both the exact process and the compiled process. The initial state of the system consists of an otherwise empty environment containing a $4\times 4$ central region fully occupied by rabbits and foxes, in total $4\times 4\times 15=240$ of each. The populations display a boom-and-bust cycle for $d_{p}\in\{8,\ldots,12\}$. The objective for REINFORCE training, performed over the first $T_{\mathrm{RF}}=50$ time-steps was

$\mathcal{L}^{\mathrm{RF}}(\varphi)=\sum_{t=1}^{T_{\mathrm{RF}}}\big\|\mathbb{E}_{z_{0:T_{\mathrm{RF}}}\sim\tilde{P}_{\varphi}}[N_{t}]-N^{*}_{t}\big\|^{2}$

with $N_{t}=\left(\sum_{i}r_{i}(t),\sum_{i}f_{i}(t)\right)$ the total populations of rabbits and foxes at time-step $t$ and $N^{\star}_{t}$ the exact-process average over $1000$ seeds.

REINFORCE training substantially improved the quality of the compiled model’s population mean for $t\in\{1,\ldots,T_{\mathrm{RF}}\}$, restoring the monotonic relationship between $d_{p}$ and average total rabbit population in the early phase of the dynamics. Shortly thereafter, more significant departures emerge from the exact process than were evident in the pre-REINFORCE compilation, suggesting that ‘reward hacking’ poses a risk even with models built from a small number of unique kernels.

### IV.3 Market simulator

This demonstration compiles a stochastic program whose target kernel belongs to a real system known only through its recorded history: the day-to-day movement of financial markets. The data is a panel of $N=14$ daily series covering the major asset classes (US and international stocks, government bonds, corporate credit, exchange rates, gold, oil, copper, and a volatility index) over $4{,}802$ trading days from 2007 to 2026 (Appendix M.1). Writing $x_{t}$ for the panel’s state on day $t$, the target is the one-day transition kernel $P(x_{t}\mid c_{t})$, where the context $c_{t}=(x_{t-B},\ldots,x_{t-1})$ collects the $B$ preceding days. This is target case (c) trajectory data of § III.1. History supplies a few thousand (context, next day) pairs, and we cannot query the target kernel at an input of our choosing. Each series contributes one number per trading day, its move, the day’s change of the log price (Appendix M.1).

Figure 9: The market simulator as a directed factor graph. Grey squares are real observed days seeding the rollout; green squares are generated days. Each dashed box is one application of the one-day kernel $K_{\theta}$, weight-tied across all days: a two-step conditional TCM (Appendix L) whose two BMs are both conditioned on the clamped context $c_{t}$ (pink), the noisier $\mathrm{BM}_{2}$ drafts the next day’s state, and the cleaner $\mathrm{BM}_{1}$ refines that draft, which it receives through the denoising coupling (blue). Each sampled day (green arrows) enters the contexts of the $B$ following days. The drawing shows $B=3$ context days for readability; the model uses $B=5$.

Markets are close to efficient: any dependable pattern in the direction of a day’s moves would be traded away, leaving move direction essentially unpredictable from public history [31]. We therefore do not attempt prediction. What survives efficiency is the joint distribution of the moves, whose robust regularities are known as the stylized facts of asset returns [21]: same-day moves are strongly correlated across assets, calm and turbulent days cluster in time (volatility clustering), and extreme moves hit many assets at once (markets crash together). A model that reproduces these facts is a market simulator: a generator of synthetic market histories, used in finance for stress-testing and risk estimation (Appendix M.1). The kernel is accordingly judged on the statistics of its long rollouts, not on any single prediction.

Each day is discretized into $x_{t}\in\{-1,1\}^{56}$, $4$ bits per asset class, encoding $8$ quantiles of the market movement (see Appendix M.2). The kernel is compiled to a conditional Thermodynamic Consistency Model (TCM, Appendix L). A TCM is a chain of two BM kernels, both conditioned on the clamped $B=5$-day context, in which the first samples a draft of the next day and the second refines it. The simulator is the rollout of Fig. 9 (Appendix M.3): starting from a real $B$-day window, the kernel samples the next day, the sampled day is appended to the context while the oldest day drops out, and the kernel is applied to the updated context. The same kernel, with the same parameters, acts on every day, so the program is a weight-tied chain over process time. We call this a feedback rollout, since after the first $B$ days every context the kernel sees is assembled from its own outputs.

The target conditional ranges over $2^{56}$ outputs, and the kernels that compile it carry over a thousand hidden spins per step, so its conditional cannot be explicitly normalized, the intractable-model case (2) of § III.1. Each step is trained by conditional CD with the adaptive correlation penalty on the $\approx 3{,}300$ recorded pairs (Appendices M.5 and M.6). This per-kernel compilation is the first of two training stages.

Here there is no target conditional to compare against to calculate execution error as the target is accessed only through recorded pairs. Therefore, we judge the compiled program from its readouts, under the same conditions that will be used in deployment: 256 rollouts of $1{,}200$ days each, seeded with real held-out windows, after which the kernel sees only its own outputs. Three error terms, one per stylized fact, measure performance: the error in the matrix of same-day sign correlations between assets, the error in the autocorrelation of the panel-wide volatility, defined as the day’s move magnitude averaged over the 14 series, and the error in the frequency of joint extreme down-moves. We compare results across different models (single BM, TCM, TCM+REINFORCE) by leveraging two training-free baselines. The first, IID day-resampling, draws whole historical days with replacement, which reproduces every same-day statistic of the training data by construction but carries no structure in time. The second, independent per-series Markov chains, fits one eight-state transition matrix per series by counting on the training split, which captures the dynamics of each series but renders the series independent of one another. Each error term is then divided by the same error evaluated on the baseline that lacks the corresponding structure, the volatility term by the day-resampler and the correlation and tail terms by the Markov chains, so each baseline scores one on its own term and a ratio below one means the compiled model captures structure that baseline cannot represent. Definitions, the data split, and a sanity check (the simulator must not invent the predictability that market efficiency rules out) are given in Appendix M.4.

Table 2: Stylized-fact errors of long feedback rollouts against held-out real data: the three normalized error terms and their sum, the composite of Eq. (114) (256 rollouts of $1{,}200$ days; lower is better). Each term is normalized by the training-free baseline built to fail it, so that baseline’s entry is $1$ by definition. The learned kernels beat both baselines on the composite, and REINFORCE post-training improves it by a further $27\%$.

| | error terms | | | |
| --- | --- | --- | --- | --- |
| System | corr. | vol. | tail | composite |
| indep. Markov chains | 1.000 | 0.961 | 1.000 | 2.961 |
| iid day-resampling | 0.176 | 1.000 | 0.475 | 1.651 |
| single conditional BM | 0.239 | 0.483 | 0.095 | 0.818 |
| conditional TCM (stage 1) | 0.242 | 0.378 | 0.047 | 0.667 |
| TCM + REINFORCE (stage 2) | 0.202 | 0.202 | 0.082 | 0.486 |

Figure 10: Composite stylized-fact error, stacked by its three terms (the numbers of Table 2; lower is better).

The resulting scores are reported in Table 2 and Fig. 10. Moreover, Fig. 11 shows the statistics behind them. The compiled two-step TCM reaches a composite error of $0.667$, below both baselines on the composite. Its noisiest step run alone, corresponding to a single conditional BM used as a complete model of the kernel (Appendix L.4), scores $0.818$. This means that the TCM setup (two BMs chained together) provides a meaningful improvement. The TCM also holds its quality far better when trained past its best point (Appendix M.8). The dominant error from the model in stage 1 (Fig. 11 b) is the volatility autocorrelation.

Figure 11: Rollout statistics against held-out real data (256 rollouts of $1{,}200$ days).(a) Same-day sign correlations of all 91 asset pairs, simulated vs. real: the compiled kernels lie on the diagonal, while the independent-Markov baseline carries none of this structure (iid resampling matches this panel by construction and is omitted). (b) Autocorrelation of the panel-wide volatility, the day’s move magnitude averaged across the 14 series. Both training-free baselines are flat beyond lag 1. Stage 1 overshoots at short lags and decays too fast while REINFORCE post-training pulls the curve closer to the real one. Grey bands are bias-corrected 95% block-bootstrap intervals on the real statistics. The errors are given in the 2nd column of table 2. (c) Probability that at least $m$ of the 14 series post an extreme down-move on the same day (log scale): extreme moves arrive together, orders of magnitude more often than independent series would allow (dotted), and the compiled kernels reproduce this.

The variationally compiled TCM is optimized to approximate the simulator trajectory wise, but has no guarantees of reproducing the stylized facts. We post-train the whole weight-tied chain on 20-day rollouts with REINFORCE, using the linearized-functional reward of Eq. (28) to match a vector of window statistics chosen to parallel the three scored axes (Appendix M.7). The composite error falls from $0.667$ to $0.486$, and most of the error reduction comes from the volatility clustering (Fig. 10). The reward sees only short rollouts of the training split, 20 generated days per trajectory, while the evaluation scores feedback rollouts of 1,200 days on held-out data. The improvement therefore reflects generalization along two axes that the training signal does not contain: from 20-day windows to 1,200-day rollouts, and from the training split to held-out data. Since the reward statistics were chosen to parallel the scored terms, the claim is only that the improvement transfers, not that post-training improved anything that wasn’t already specified as part of the reward.

### IV.4 Meta-EBMs: sampling beyond hardware-native energies

In this example, we focus on sampling from stationary distributions corresponding to energies that are not natively expressible by the hardware substrate. We refer to this construction as a meta-EBM. Rather than compiling the target EBM and then sampling it, a meta-EBM is the compilation of the Gibbs sampling program that samples it. The Gibbs sampling algorithm decomposes into local, detailed-balanced update kernels, each kernel being a target conditional that can be compiled to any hardware substrate using variational compilation. In this way, the hardware is able to sample from any family of distributions that arise as stationary measures of compiled Markov chains (the formal construction is collected in Appendix J).

Take as target EBM any thermodynamic hypergraphical model (THM, § II.1), namely a distribution $p_{\varphi}(x)\propto e^{-E_{\varphi}(x)}$ on $x\in\{-1,+1\}^{d}$ whose energy is a sum of local terms on an interaction hypergraph, cf. Eq. (1). We write $\pi\equiv p_{\varphi}$ for this target. Its MCMC sampling algorithm can be unrolled to a DFG. In particular, the elementary Gibbs update resamples a block $A$ from its exact conditional while holding its complement $A^{c}$ fixed, yielding the target conditional

$p\!\left(x_{A}\mid x_{\partial A}\right)=\frac{e^{-E(x_{A},\,x_{A^{c}})}}{\sum_{x_{A}^{\prime}}e^{-E(x^{\prime}_{A},\,x_{A^{c}})}}$

(38)

where $\partial A$ denotes the Markov blanket of $A$, i.e. the set of nodes that share a hyperedge with a node in $A$. This target conditional is itself a small normalized EBM whose energy is the target energy with $x_{A^{c}}$ clamped. Each such update is in detailed balance with $\pi$ and thus leaves $\pi$ invariant. The conditional is then compiled to a thermodynamic kernel (§ III.1), with $x_{A^{c}}$ playing the role of the clamped input and the resampled block $x_{A}$ playing the role of the output.

The compiled kernels alone do not yet form a sampler, since we must specify the order in which each kernel is sampled. This choice is the sampling schedule. The schedule does not affect correctness, because each kernel leaves $\pi$ invariant and a composition of $\pi$-invariant kernels is again $\pi$-invariant, so any schedule that keeps visiting every site converges to the correct stationary law under the usual irreducibility and ergodicity conditions. However, one must be careful when resampling sites in parallel, since a simultaneous update is a valid Gibbs move only when neither site lies in the blanket of the other. This can be avoided by using a chromatic sampling schedule. Properly coloring the interaction hypergraph (§ II.1) guarantees that same-color sites share no hyperedge and have disjoint blankets, so an entire color class can be sampled in parallel while the update remains exact. Compilation itself is schedule-independent, since each kernel is compiled once from its blanket conditional and the same compiled kernels run under any schedule, making the schedule a runtime choice rather than a property of the couplings.

We demonstrate the meta-EBM construction for a target EBM with three-body interactions compiled to the Z1 substrate, a pairwise Ising lattice with fixed topology $\mathcal{E}_{\mathrm{Z1}}$,

$E_{\text{native}}(s)\;=\;-\sum_{i}h_{i}\,s_{i}\;-\;\tfrac{1}{2}\!\!\sum_{(i,j)\in\mathcal{E}_{\mathrm{Z1}}}\!\!J_{ij}\,s_{i}s_{j}.$

(39)

The target is

$E(x)=-\sum_{n}W_{n}\,x_{n}\;-\;\tfrac{1}{2}\sum_{(m,n)}W_{mn}\,x_{m}x_{n}\\
\;-\;\tfrac{1}{3!}\sum_{(n,m,m^{\prime})}W^{(3)}_{nmm^{\prime}}\,x_{n}x_{m}x_{m^{\prime}}.$

(40)

The sums run over ordered tuples of distinct sites, with fully symmetric couplings. In (41) below, they run over the tuples that contain $n$. The energy contains terms of three orders: a field $W_{n}$, a pairwise coupling $W_{mn}$, and a three-body coupling $W^{(3)}_{nmm^{\prime}}$. The target is non-native to this substrate in the order of interactions and its connectivity. Every coupled pair in $\mathcal{E}_{\mathrm{Z1}}$ sits at a lattice offset $(dx,dy)$ with $dx+dy$ odd, so the lattice is a chessboard, and every Z1-realizable Ising model is an RBM-like bipartite model that cannot host a dense interaction graph. In addition to these limitations, every programmable weight in (39) has finite dynamic range, $|J_{ij}|\leq J_{\max}$ and $|h_{i}|\leq h_{\max}$.

In the example, we run single-site Gibbs sampling, the case of (38) in which every block shrinks to a single node $A=\{n\}$. Each target kernel is then a conditional Bernoulli distribution, $K_{n}\!\left(x_{n}\,\middle|\,x_{\partial n}\right)\propto e^{\theta_{n}\!\left(x\right)\,x_{n}}$, whose half log-odds follows from differentiating (40) at $x_{n}=\pm 1$,

$\theta_{n}(x)\;=\;W_{n}\;+\;\tfrac{1}{2}\sum_{(m,n)}W_{mn}\,x_{m}\\
\;+\;\tfrac{1}{3!}\sum_{(n,m,m^{\prime})}W^{(3)}_{nmm^{\prime}}\,x_{m}x_{m^{\prime}}.$

(41)

The substrate kernel realizes this conditional with a pairwise Ising energy on the blanket inputs $x$, hidden spins $w\in\{-1,+1\}^{n_{h}}$, and one output $y$. Marginalizing the hidden layer gives a logistic regression in which the forward half log-odds carries one additive softplus feature per hidden spin,

$\theta_{y}(x)\;=\;\underbrace{J_{xy}^{\top}x+h_{y}}_{\text{affine in }x}\\
+\sum_{a=1}^{n_{h}}\tfrac{1}{2}\Bigl[\mathrm{sp}\bigl(-2(\alpha_{a}^{\top}x-\beta_{a})\bigr)-\mathrm{sp}\bigl(-2(\alpha_{a}^{\top}x+\beta_{a})\bigr)\Bigr],$

(42)

where $\alpha_{a}$ is the input-to-hidden coupling of spin $a$ and $\beta_{a}$ its coupling to the output. The full derivation is given in Appendix J.2. This is the pattern of the closed-form PNOT example of Appendix E, in which affine log-odds require no hidden spins while each nonlinearity requires one. Matching (42) to the target logit (41) then proceeds term by term from lowest to highest order. The constant $W_{n}$ is absorbed exactly by the output bias $h_{y}$ and the linear coefficients $\tfrac{1}{2}W_{mn}$ by the direct input–output couplings $J_{xy}$, with no hidden spins involved. Each bilinear term is reproduced by one hidden spin acting as a soft product gate, obtained by aligning its input projection $\alpha_{a}$ with the pair $(x_{m},x_{m^{\prime}})$ and driving the coupling large, which sharpens the softplus difference in (42) toward a ReLU. The contribution of the spin then converges to the product $x_{m}x_{m^{\prime}}$, with a residual that decays exponentially in the coupling magnitude. Distinct hidden spins do not interact and their contributions add by superposition, so one hidden spin per three-body hyperedge touching site $n$ reproduces the entire conditional (41), up to $n_{h}=8$ per site for the sparse target used here (Fig. 12 a). On a fully connected substrate with unbounded couplings the compilation is exact and the loss infimum is zero.

The Z1 hardware substrate introduces two error sources. One is the finite dynamic range of the coupling $|J|\leq J_{\max}$. Here we treat this value as a free parameter and sweep different choices of it. The other source of error is the hardware topology. On the bipartite chessboard, a spin that is simultaneously a pairwise neighbor and a three-body partner of site $n$ cannot keep both its affine edge and its bilinear edge, leaving an irreducible per-site residual that persists at any value of the cap (the placement argument is given in Appendix J.2). The following numerics isolate the first source: the kernels are compiled over a fully connected spin set with only the imposed dynamic-range constraint, so $J_{\max}$ is the single tunable knob of the comparison, and every deviation from ideal behavior is attributable to the cap. The connectivity residual would also contribute but is not simulated here.

We consider a three-body Ising target on $d=12$ spins, small enough that the full $2^{12}$-state distribution is enumerable and every quantity can be computed exactly. 18 pairwise couplings and 20 three-body hyperedges are drawn uniformly at random from the pairs and triples of the 12 sites, with the fields and coupling magnitudes sampled i.i.d. from $\mathcal{N}(0,\,0.6^{2})$. The per-site kernels are compiled variationally under a uniform input measure $\mu_{\ell}=\mathcal{U}$, with no context matching.

We sweep the cap from $J_{\max}=10$ down to $J_{\max}=0.3$, where the coupling cap badly clips the conditional logits, and at each setting we run the compiled chain to stationarity and measure its exact marginal error against the ideal chain for the logical target $p_{\mathrm{L}}\equiv p_{\varphi}$ (measurement definitions are collected in Appendix J.3). Figure 12 b shows the result. For each compiled chain, the layer-wise error saturates within $t\approx 3$ sweeps and stays flat thereafter, instead of growing linearly in depth as the naive budget of (70) would allow. The plateau itself matches a parameter-free prediction, the floor

$\tilde{\delta}_{t}\leq\frac{\bar{\varepsilon}}{1-\rho_{0}}$

(43)

of (74), with $\tilde{\delta}_{t}\equiv\|\tilde{q}_{t}-q_{t}\|_{\mathrm{TV}}$ denoting the marginal error after the $t$ th Gibbs sweep. Here the per-step residual $\bar{\varepsilon}$ is the worst-case conditional total variation of the compiled kernels, $\bar{\varepsilon}=\max_{\ell}\eta_{\ell}$, and $\rho_{0}\equiv\rho(P)$ is the contraction coefficient of the ideal sweep $P$, defined in Eq. (66). The measured stationary error tracks this prediction across the full cap sweep, spanning over a decade of error, from $0.46$ at the most aggressive cap down to $2.4\times 10^{-2}$ at $J_{\max}=10$, at fixed $\rho_{0}=0.28$. The measured floor sits consistently at $\approx 0.6\times$ the bound, which makes the bound a reasonably tight upper envelope rather than an order-of-magnitude estimate.

The same sweep exposes the degradation mechanism analyzed in Appendix G.2. As $J_{\max}$ tightens, the floor climbs not because the chain mixes worse, since $\rho$ is fixed by the target and not by the substrate, but because the per-step residual $\bar{\varepsilon}$ rises as the cap clips sharper and sharper logits. The cap thus traces out the entire error budget of the meta-EBM along a single axis, and the perturbation bound converts the per-step budget into a bound on the stationary sampling bias. At the maximum cap $J_{\max}=10$ the observable-level picture agrees, with per-site expectations of the compiled chain tracking ideal Gibbs (mean single-site error $\approx 5\times 10^{-3}$) and relaxing onto the exact stationary values within roughly three sweeps. Full per-site detail, including uniformity across equilibrium occupancies, is given in Appendix J.3.

Figure 12: A meta-EBM circuit and its un-mitigated error floor. (a) The meta-EBM circuit: a sparse three-body Ising target is sampled by single-site Gibbs, whose per-site updates $K_{n}$ are compiled into thermodynamic kernels $\tilde{K}_{n}$ and composed into an MCMC chain. The zoomed-in inset shows one kernel, a native pairwise EBM with a single hidden layer (here up to $n_{h}=8$), emulating a three-body Gibbs update. (b) Measured stationary error of the compiled chain against the parameter-free floor $\bar{\varepsilon}/(1-\rho)$ predicted by the perturbation bound (73), one point per coupling cap $J_{\max}$. The measured floor is the large-$t$ plateau of the exact marginal error $\|\tilde{\pi}_{t}-\pi_{t}\|_{\mathrm{TV}}$, reached within $t\approx 3$ sweeps, with each sweep being a pass over all the color classes. Data is from the enumerable $d=12$ target, which has a contraction coefficient $\rho_{0}\approx 0.28$ (estimated using exact diagonalization). The kernels are compiled with the cap as the only substrate constraint; the connectivity floor of the Z1 lattice (Appendix J.2) is not part of this measurement.

### IV.5 Gaussian stochastic circuits

Linear-Gaussian models appear throughout applied probability, from spatial statistics [72] and Kalman filtering [48] to Bayesian optimization [76] and the simulation of stochastic differential equations [73]. Here the target is a Gaussian stochastic circuit, a stochastic circuit in which every gate is a linear-Gaussian conditional, so the joint law of all wires is multivariate Gaussian. The graphical models literature calls this object a Gaussian Bayesian network [75, 52]. We compile it to the thermodynamic hardware of § II.2. Since the hardware operates on binary variables, we discretize each real-valued variable of the process and encode it in a group of spins. The discretization couples all pairs of spins that encode interacting variables, so the coupling graph of the compiled energy is denser than the hardware lattice, and running

...[1264 lines truncated]