Page image: https://arxiv.org/abs/2510.23972v2/mixing_exp_4.png

An efficient probabilistic hardware architecture for diffusion-like models

 License: CC BY-NC-ND 4.0 

 arXiv:2510.23972v2 [cs.LG] 10 Dec 2025

# An efficient probabilistic hardware architecture for diffusion-like models

 Andraž Jelinčič Thanks: These authors contributed equally to this work. Affiliation: Extropic Corp. Owen Lockwood Affiliation: Extropic Corp. Akhil Garlapati Affiliation: Extropic Corp. Peter Schillinger Affiliation: Extropic Corp. Isaac L. Chuang Affiliation: Department of Electrical Engineering and Computer Science, Massachusetts Institute of Technology Guillaume Verdon Affiliation: Extropic Corp. Trevor McCourt$\,{}^{*,\,}$ Corresponding author: trevor@extropic.ai Affiliation: Extropic Corp. 

August 24, 2026

###### Abstract

The proliferation of probabilistic AI has prompted proposals for specialized stochastic computers. Despite promising efficiency gains, these proposals have failed to gain traction because they rely on fundamentally limited modeling techniques and exotic, unscalable hardware. In this work, we address these shortcomings by proposing an all-transistor probabilistic computer that implements powerful denoising models at the hardware level. A system-level analysis indicates that devices based on our architecture could achieve performance parity with GPUs on a simple image benchmark using approximately 10,000 times less energy.

The unprecedented recent investment in large-scale AI systems will soon put a strain on the world’s energy infrastructure. Every year, U.S. firms spend an amount larger than the inflation-adjusted cost of the Apollo program on AI-focused data centers [1, 2]. By 2030, these data centers could consume around 10% of all of the energy produced in the U.S. [3]. At the same time, model sizes, dataset sizes, and deployment footprints continue to grow rapidly.

Existing AI systems based on autoregressive large language models (LLMs) are valuable tools in white-collar fields [4, 5, 6, 7, 8, 9], and are being adopted by consumers faster than the internet [10]. However, LLMs were architected specifically for GPUs [11], hardware originally intended for graphics, whose suitability for machine learning was discovered accidentally decades later [12, 13]. Had a different style of hardware been popular in the last few decades, AI algorithms would likely have evolved in a different direction, and possibly a more energy-efficient one. This interplay between algorithm research and hardware availability is known as the “hardware lottery” [14], and it entrenches hardware–algorithm pairings that may be far from optimal.

Therefore, prudent planning calls for systematic exploration of other types of AI systems in search of energy-efficient alternatives. Active efforts include mixed-signal compute-in-memory accelerators [15], photonic neural networks [16], and neuromorphic processors that emulate biological spiking [17, 18]. These approaches explicitly confront the fact that computation is a physical process and that respecting physical constraints can lead to qualitatively different designs.

Probabilistic computing is an attractive approach because it can connect directly to AI at the system level via Energy-Based Models (EBMs). EBMs are a well-established model class in contemporary deep learning and have been competitive with the state of the art in tasks like image generation and robotic path planning [19, 20]. Using probabilistic hardware to accelerate EBMs falls under the broad umbrella of thermodynamic computing [21], in which computation is expressed in terms of stochastic dynamics on energy landscapes.

Figure 1: Leveraging CMOS probabilistic hardware in ultra-efficient AI systems. The central result of this article: an all-transistor probabilistic computer running a denoising thermodynamic model (DTM) could match GPU performance on a simple modeling benchmark while using about $\numprint{10000}\times$ less energy. All models are trained on binarized Fashion-MNIST [22] and evaluated with Fréchet Inception Distance (FID) [23]. DTM variants are of increasing depth, chaining 2–8 sequential Energy-Based Models (EBMs). GPU baselines cover single-step VAE [24] and GAN [25], plus DDPM [26] at varying numbers of steps. We also compare DTM to a monolithic EBM across multiple mixing-time limits. The horizontal axis shows the energy needed for generating a single new image using the trained model (inference).

Hardware implementations of EBMs work with special model families that adhere to physical constraints such as locality, sparsity, and limited connection density. Thanks to these constraints, probabilistic computers can utilize specialized stochastic circuitry to efficiently and quickly produce samples from a Boltzmann distribution [27]. Depending on the precise kind of hardware being used, this sampling may occur as part of the natural dynamics of the device [28, 29, 30, 31, 32] or may be orchestrated using an algorithm like Gibbs sampling [33, 34, 35, 17].

Past attempts at EBM accelerators have suffered from issues at both the architectural and hardware levels. All previous proposals used EBMs as monolithic models of data distributions, which is known to be challenging to scale [37]. Additionally, existing devices have relied on exotic components such as magnetic tunnel junctions as sources of intense thermal noise for random-number generation (RNG) [38, 39, 35]. These exotic components have not yet been tightly integrated with transistors in commercial CMOS processes and do not currently constitute a scalable solution [40, 41, 42].

In this work, we address these issues and propose a commercially viable probabilistic computing system that is designed for thermodynamic hardware from the outset. At the modeling level, we introduce Denoising Thermodynamic Models (DTMs), which repurpose hardware EBMs as denoising steps rather than monolithic models of the data distribution, thereby mitigating the mixing–expressivity tradeoff that plagues monolithic EBMs. At the architectural level, we propose the Denoising Thermodynamic Computer Architecture (DTCA), which tightly integrates DTMs into probabilistic hardware built from sparse, locally connected Boltzmann machines and an all-transistor RNG. Finally, we perform a system-level energy analysis, using measurements from an experimental thermodynamic RNG chip together with physical models and simulations, and show that a device based on this architecture could match the performance of GPU-based generative models on binarized Fashion-MNIST (as measured by Fréchet Inception Distance) while using approximately 10,000 times less energy per generated sample.

The remainder of this article will substantiate the results presented in Fig. 1, which are based on a combination of measurements from real circuits, physical models, and simulations. To begin, we introduce a fundamental compromise inherent in using EBMs as standalone models of data, which we refer to as the mixing–expressivity tradeoff. We then discuss how this compromise can be avoided by wielding EBMs as part of a denoising process rather than monolithically. Next, we outline how to build a hardware system using DTMs to implement this denoising process at a very low level. Then, we study simulations of this hardware system, further justifying the results shown in Fig. 1 and highlighting some of the practical merits of DTMs compared to existing approaches. Finally, we conclude by discussing how the capabilities of probabilistic accelerators for machine learning may be scaled by merging them with traditional neural networks (NNs). We demonstrate that such a hybrid model composed of a DTM and a neural network can achieve performance parity with a purely NN-based model on the CIFAR-10 benchmark while using a ten times smaller neural network component (both in terms of the number of parameters and FLOPs) and thus consuming roughly an order of magnitude less energy in total.

## I The Challenge with EBMs

The fundamental problem of machine learning is inferring the probability distribution that underlies some data [43, 44]. An early approach [45] to this was to use a monolithic EBM (MEBM) to fit a data distribution directly by shaping a parameterized energy function $\mathcal{E}$:

$P(x;\theta)\propto e^{-\mathcal{E}(x,\theta)},$

(1)

where $x$ is a random variable representing the data and $\theta$ represents the parameters of the EBM.

Fitting an MEBM corresponds to assigning low energies to values of $x$ where data are abundant and high energies to values of $x$ that are far from data. Real-world data are often clustered into distinct modes [46, 47], meaning that an MEBM that fits data well will have a complex, rugged energy landscape with many deep valleys surrounded by tall mountains. This complexity is illustrated by the cartoon in Fig. 2 (a).

Unlike the systems we propose, existing probabilistic computers based on MEBMs struggle with the multimodality of real-world data, which hinders their efficiency. Namely, the amount of energy the computer must expend to draw a sample from the MEBM’s distribution can be tremendous if its energy landscape is very rough.

Specifically, sampling algorithms that operate in high dimensions (such as Gibbs sampling [4]) are locally informed iterative procedures, meaning that they sample a landscape by randomly making small movements in the space based on low-dimensional information. When using such a procedure to sample from Eq. (1), the probability that the iteration will move up in energy to some state $X[k+1]$ is exponentially small in the energy increase compared to the current state $X[k]$, i.e.,

$\mathbb{P}(X[k+1]=x^{\prime}|X[k]=x)\propto e^{-\left(\mathcal{E}(x^{\prime})-\mathcal{E}(x)\right)}.$

(2)

For large differences in energy, like those encountered when trying to move between two valleys separated by a significant barrier, this probability can be very close to zero. In standard Markov-chain analyses, such barriers lead to exponentially large expected transition times between modes, which is reflected in a rapidly growing mixing time.

The mixing–expressivity tradeoff (MET) summarizes this issue with existing probabilistic computer architectures, reflecting the fact that modeling performance and sampling hardness are coupled for MEBMs. Specifically, as the expressivity (modeling performance) of an MEBM increases, its mixing time (the amount of computational effort needed to draw independent samples from the MEBM’s distribution) becomes progressively longer, resulting in expensive inference and unstable training [49, 50]; see Appendix G for a definition of mixing time.

The empirical effect of the MET on the efficiency of MEBM-based probabilistic computing systems is illustrated in Fig. 2 (b). Mixing time increases very rapidly with performance, inflating the amount of energy required to sample from the model. The effect of this increased mixing time is reflected in Fig. 1: despite the MEBM-based solution using the same EBMs and underlying hardware as the DTM-based solution, its energy consumption is several orders of magnitude larger due to the glacially slow mixing.

Figure 2: The mixing–expressivity tradeoff. (a) A cartoon illustrating the mixing–expressivity tradeoff in EBMs. It shows a projection of an energy landscape fit to a simple dataset. The “airplane” mode is well separated from the “dog” mode, with very little data in between. Progressively better fits of the EBM to the data tend to feature larger energy barriers $\Delta E$ between the modes, making the EBM increasingly difficult to sample from. (b) An example of the effect of the mixing–expressivity tradeoff on model performance as measured using the Fashion-MNIST dataset. The blue curve in the plot shows the results of experiments on MEBMs with limited allowed mixing time. Performance and mixing time are strongly correlated. Mixing times were computed by fitting an exponential function to the large-lag behavior of the autocorrelation function; see Appendix L. In contrast, a DTM (orange cross) has higher performance despite substantially lower sampling requirements.

## II Denoising thermodynamic models

The MET makes it clear that MEBMs have a flaw that makes them challenging and energetically costly to scale. However, this flaw is avoidable, and many types of probabilistic machine learning models have been developed to solve the distribution modeling problem while circumventing the MET.

Denoising diffusion models were explicitly designed to sidestep the MET by gradually building complexity through a series of simple, easy-to-sample probabilistic transformations [26]. By doing so, they allowed for much more complex distributions to be expressed given a fixed compute budget and substantially expanded the capabilities of generative models [51, 52, 53].

DTMs merge EBMs with diffusion models, offering an alternative path for probabilistic computing that mitigates the MET. DTMs are a slight generalization of recent work from deep learning practitioners that has pushed the frontier of EBM performance [54, 55, 56, 57].

Instead of trying to use a single EBM to model the data, DTMs chain many EBMs to gradually build up to the complexity of the data distribution. This gradual buildup of complexity allows the landscape of each EBM in the chain to remain relatively simple (and easy to sample) without limiting the complexity of the distribution modeled by the chain as a whole; see Fig. 2 (b).

Denoising models attempt to reverse a process that gradually transforms the data distribution $Q(x^{0})$ into simple noise. This forward process is given by the Markov chain

$Q(x^{0},\dots,x^{T})=Q(x^{0})\prod_{t=1}^{T}Q(x^{t}|x^{t-1}).$

(3)

The forward process is typically chosen such that it has a unique stationary distribution $Q(x^{T})$, which takes a simple form (e.g., Gaussian or uniform).

Reversal of the forward process is achieved by learning a set of distributions $P_{\theta}(x^{t-1}|x^{t})$ that approximate the reversal of each conditional in Eq. (3). In doing so, we learn a map from simple noise to the data distribution, which can then be used to generate new data.

In traditional diffusion models, the forward process is made to be sufficiently fine-grained (using a large number of steps $T$) such that the conditional distribution of each step in the reverse process takes some simple form (such as Gaussian or categorical). This simple distribution is parameterized by a neural network, which is then trained to minimize the Kullback–Leibler (KL) divergence between the joint distributions $Q$ and $P_{\theta}$,

$\mathcal{L}_{DN}(\theta)=D\left(Q(x^{0},\dots,x^{T})\middle\|P_{\theta}(x^{0},\dots,x^{T})\right),$

(4)

where the joint distribution of the model is the product of the learned conditionals:

$P_{\theta}(x^{0},\dots,x^{T})=Q(x^{T})\prod_{t=1}^{T}P_{\theta}(x^{t-1}|x^{t}).$

(5)

See Appendix B.B.2 for more details.

EBM-based denoising models approach the problem from a different angle [54]. In many cases, it is straightforward to re-cast the forward process in an exponential form,

$Q(x^{t}|x^{t-1})\propto e^{-\mathcal{E}^{f}_{t-1}\left(x^{t-1},x^{t}\right)},$

(6)

where $\mathcal{E}^{f}_{t-1}$ is the energy function associated with the forward process step that adds noise to $x^{t-1}$. We then use an EBM with a particular energy function to model the conditional, i.e.,

$P_{\theta}(x^{t-1}|x^{t})\propto e^{-\left(\mathcal{E}^{f}_{t-1}\left(x^{t-1},x^{t}\right)+\mathcal{E}^{\theta}_{t-1}\left(x^{t-1},\theta\right)\right)}.$

(7)

In this parameterization, the dependence on $x^{t}$ enters entirely through the forward energy $\mathcal{E}^{f}_{t-1}(x^{t-1},x^{t})$, which constrains $x^{t-1}$ to stay close to the noisy input $x^{t}$, while $\mathcal{E}^{\theta}_{t-1}$ shapes the local structure of the distribution over $x^{t-1}$.

Equation (7) allows for a compromise between the number of steps in the approximation to the reverse process and the difficulty of sampling at each step. As the number of steps in the forward process is increased, the effect of each noising step becomes smaller, meaning that $\mathcal{E}^{f}_{t-1}$ more tightly binds $x^{t}$ to $x^{t-1}$. This binding can simplify the distribution given in Eq. (7) by imposing an energy penalty that prevents it from being strongly multimodal; see Appendix B.B.4 for further discussion.

As illustrated in Fig. 3 (a), models of the form given in Eq. (7) reshape simple noise into an approximation of the data distribution. Increasing $T$ while holding the EBM architecture constant simultaneously increases the expressive power of the chain and makes each step easier to sample from, entirely bypassing the MET.

To maximally leverage probabilistic hardware for EBM sampling, DTMs generalize Eq. (7) by introducing latent variables $\{z^{t}\}$:

$P_{\theta}(x^{t-1}|x^{t})\propto\sum_{z^{t-1}}e^{-\left(\mathcal{E}^{f}_{t-1}\left(x^{t-1},x^{t}\right)+\mathcal{E}^{\theta}_{t-1}\left(x^{t-1},z^{t-1},\theta\right)\right)}.$

(8)

Introducing latent variables allows the size and complexity of the probabilistic model to be increased independently of the data dimension. In this generalized form, $\mathcal{E}^{f}_{t-1}$ still enforces proximity between $x^{t-1}$ and $x^{t}$, while $\mathcal{E}^{\theta}_{t-1}$ uses the latent variables $z^{t-1}$ to enrich the local conditional structure without directly depending on $x^{t}$.

A convenient property of DTMs is that if the approximation to the reverse-process conditional is exact ($P_{\theta}(x^{t-1}|x^{t})\to Q(x^{t-1}|x^{t})$), one also learns the marginal distribution at $t-1$,

$Q(x^{t-1})\propto\sum_{z^{t-1}}e^{-\mathcal{E}^{\theta}_{t-1}\left(x^{t-1},z^{t-1},\theta\right)}.$

(9)

See Appendix B.B.6 and Ref. [54] for further details and discussion of this property. Note that it relies on the normalizing constant associated with the distribution in Eq. (6) being independent of $x^{t-1}$.

Figure 3: The denoising thermodynamic computer architecture. (a) Traditional diffusion models have simple conditionals and must take small steps when approximating the reverse process. Since EBMs can express more complex distributions, DTMs can take potentially much larger steps. (b) A sketch of how a chip based on the DTCA chains hardware EBMs to approximate the reverse process. Each EBM is implemented by distinct circuitry, parts of which are dedicated to receiving the inputs and conditionally sampling the outputs and latents. (c) An abstract diagram of a hardware EBM. The state variables $x^{t}$ and $x^{t-1}$ map onto distinct physical degrees of freedom represented by the blue and green nodes, respectively. The coupling between these two sets of nodes implements the forward process energy function $\mathcal{E}_{t}^{f}\left(x^{t-1},x^{t}\right)$. The set of orange nodes represents a set of latent variables $z^{t-1}$. The couplings between these nodes and to the $x^{t-1}$ nodes implements $\mathcal{E}_{t-1}^{\theta}\left(z^{t-1},x^{t-1}\right)$.

## III Denoising Thermodynamic Computers

The Denoising Thermodynamic Computer Architecture (DTCA) tightly integrates DTMs into probabilistic hardware, allowing for the highly efficient implementation of EBM-aided diffusion models.

Practical implementations of the DTCA utilize natural-to-implement EBMs that exhibit sparse and local connectivity, as is typical in the literature [33]. This constraint allows sampling of the EBM to be performed by massively parallel arrays of primitive circuitry that implement Gibbs sampling. Refer to Appendices C and D for further theoretical discussion of the hardware architecture.

A key feature of the DTCA is that $\mathcal{E}^{f}_{t-1}$ can be implemented efficiently using our constrained EBMs. Specifically, for both continuous and discrete diffusion, $\mathcal{E}^{f}_{t-1}$ can be implemented using a single pairwise interaction between corresponding variables in $x^{t}$ and $x^{t-1}$; see Appendices B.B.1 and D.D.1 for details. This structure can be reflected in how the chip is laid out to implement these interactions without violating locality constraints.

Critically, Eq. (8) places no constraints on the form of $\mathcal{E}_{t-1}^{\theta}$. Therefore, we are free to use EBMs that our hardware implements especially efficiently. At the lowest level, this corresponds to high-dimensional, regularly structured latent-variable EBMs. If more powerful models are desired, these hardware latent-variable EBMs can be arbitrarily scaled by combining them into software-defined graphical models.

The modular nature of DTMs enables various hardware implementations. For example, each EBM in the chain can be implemented using distinct physical circuitry on the same chip, as shown in Fig. 3 (b). Alternatively, the various EBMs may be split across several communicating chips or implemented by the same hardware, reprogrammed with distinct sets of weights at different times. For any given EBM in the chain, both the data variables $x^{t}$, $x^{t-1}$ and the latent variables $z^{t-1}$ are physically embodied in sampling circuits that are connected in a simple way that reflects the structure of Eq. (7). This variable structure is shown schematically in Fig. 3 (c).

To understand the performance of a future hardware device, we developed a GPU simulator of the DTCA and used it to train a DTM on the Fashion-MNIST dataset. We measure the performance of the DTM using FID and utilize a physical model to estimate the energy required to generate new images. These numbers can be compared to conventional algorithm/hardware pairings, such as a VAE running on a GPU; these results are shown in Fig. 1.

The DTM that produced the results shown in Fig. 1 used Boltzmann machine EBMs. Boltzmann machines, also known as Ising models in physics, use binary random variables and are the simplest type of discrete-variable EBM.

Boltzmann machines are hardware efficient because the Gibbs sampling update rule required to sample from them is simple. Boltzmann machines implement energy functions of the form

$\mathcal{E}(x)=-\beta\Big(\sum_{i\neq j}x_{i}J_{ij}x_{j}+\sum_{i=1}h_{i}x_{i}\Big),$

(10)

where each $x_{i}\in\{-1,1\}$. The Gibbs sampling update rule for sampling from the corresponding EBM is

$\mathbb{P}\left(X_{i}[k+1]=+1\mid X[k]=x\right)=\sigma\!\bigg(2\beta\Big(\sum_{j\neq i}J_{ij}\,x_{j}+h_{i}\Big)\bigg),$

(11)

which can be evaluated simply using an appropriately biased source of random bits.

Figure 4: A programmable source of random bits. (a) A laboratory measurement of the operating characteristic of our RNG. The probability of the output voltage signal being in the high state ($x=1$) can be programmed by varying an input voltage. The relationship between $\mathbb{P}(x=1)$ and the input voltage is well-approximated by a sigmoid function. The inset shows the output voltage signal as a function of time for different input voltages. (b) The autocorrelation function of the RNG at the unbiased point ($\mathbb{P}(x=1)=0.5$). The decay is approximately exponential with the rate $\tau_{0}\approx 100\text{ns}$. (c) Estimating the effect of manufacturing variation on RNG performance. Each point in the plot represents the results of a simulation of an RNG circuit with transistor parameters sampled according to a procedure defined by the manufacturer’s PDK. Each color represents a different process corner, each for which $\sim 200$ realizations of the RNG were simulated. The “typical” corner represents a balanced case, whereas the other two are asymmetric corners where the two types of transistors (NMOS and PMOS) are skewed in opposite directions. The slow NMOS and fast PMOS case is worst performing for us due to an asymmetry in our design.

Implementing our proposed hardware architecture using Boltzmann machines is particularly simple. A device will consist of nodes connected into a regular grid. Each node represents a single Bernoulli random variable $x_{i}$, implemented as a transistor-based sampling circuit (later referred to as RNG). The bias of a sampling circuit (the probability that it produces 1 as opposed to $-1$) is constrained to be a sigmoidal function of an input voltage, allowing its update probability to be conditioned by the values of its neighbors as given in Eq. (11). This can be implemented using a simple circuit that adds currents such as a resistor network (see Appendix E.E.1).

Specifically, the EBMs employed in this work were sparse, deep Boltzmann machines comprising $L\times L$ grids of binary variables, where $L=70$ was used in most cases. Each variable was connected to several (in most cases, 12) of its neighbors following a simple pattern. At random, some of the variables were selected to represent the data $x_{t-1}$, and the rest were assigned to the latent variables $z_{t-1}$. Then, an extra node was connected to each data node to implement the coupling to $x_{t}$. See Appendix D for further details on the Boltzmann machine architecture.

Due to our chosen connectivity patterns, our Boltzmann machines are bipartite (two-colorable), meaning that nodes can be separated into two blocks, such that no two nodes within the same block are connected to each other. Since each color block can be sampled in parallel, a single iteration of Gibbs sampling corresponds to first sampling one color block conditioned on the other and then swapping their roles. Therefore, the total duration of one full Gibbs iteration (so updating all nodes) takes roughly $2\tau_{0}$ in wall-clock time, where $\tau_{0}$ is the decorrelation time of an individual RNG, that is the time it takes for a sampling circuit inside a single node of the Boltzmann machine to equilibrate. It should be noted that $\tau_{0}$ is set by the intrinsic stochastic dynamics of the subthreshold circuit and its operating point. It is not a freely tunable algorithmic parameter, but can only be modified indirectly through circuit redesign.

Starting from some random initialization, this block-sampling procedure can be repeated for $K$ iterations (where $K$ is longer than the mixing time of the sampler, typically $K\approx 1000$) to draw samples from Eq. (7) for each step in the approximation to the reverse process. For a DTM running on a DTCA chip, the total time required to draw a single sample is therefore proportional to $TK\,\tau_{0}$, where $T$ is the number of denoising steps (i.e., EBMs that the DTM is comprised of). It is important to distinguish $\tau_{0}$ from $K_{\text{mix}}$. The former is an entirely hardware-related parameter, while the latter is the number of Gibbs iterations that the abstract Boltzmann machine (irrespective of hardware implementation) needs to approximately converge to its equilibrium distribution.

To enable a near-term, large-scale realization of the DTCA, we leveraged the shot-noise dynamics of subthreshold transistors [58] to build an RNG that is fast, energy-efficient, and small. Our all-transistor RNG is programmable and has the desired sigmoidal response to a control voltage, as shown by experimental measurements in Fig. 4 (a). The stochastic voltage signal output from the RNG has an approximately exponential autocorrelation function that decays in approximately $100$ ns, as illustrated in Fig. 4 (b). As shown in Ref. [58], this time constant is much larger than the lower limit imposed by the correlation time of the noise in our transistors. The RNG could, therefore, be made much faster via an improved design. Appendix K provides further details about our RNG.

In practice, semiconductor manufacturing is never perfectly precise. Each fabrication step introduces small fluctuations in transistor characteristics, producing global shifts across wafers as well as random differences between neighboring devices on the same chip. Because these variations can change how fast or efficiently a circuit operates, it is important to verify that our approach remains reliable under realistic fabrication conditions. A practical advantage of our all-transistor RNG is that detailed and proven foundry-provided models can be used to study the effect of manufacturing variations on our circuit design. In Fig. 4 (c), we use this process development kit (PDK) to study the speed and energy consumption of our RNG as a function of both systematic inter-wafer skews to the transistor parameters (process corners) and the expected variation within a single chip. We find that the RNG works reliably despite these non-idealities, meaning it can be readily scaled to the massive grids required by the DTCA.

The energy estimates given in Fig. 1 for the probabilistic computer were constructed using a physical model of an all-transistor Boltzmann machine Gibbs sampler. The dominant contributions to this model are captured by the formula

$E=TK_{\text{mix}}L^{2}E_{\text{cell}},$

(12)

$E_{\text{cell}}=E_{\text{rng}}+E_{\text{bias}}+E_{\text{clock}}+E_{\text{comm}},$

(13)

where $E_{\text{rng}}$ comes from the data in Fig. 4 (c). The term $E_{\text{bias}}$ is estimated using a physical model of a possible biasing circuit, and $E_{\text{clock}}$ and $E_{\text{comm}}$ are derived from physical reasoning about the costs of the clock and inter-cell communications, respectively. $K_{\text{mix}}$ is the number of sampling iterations required to satisfactorily mix the chain for inference, which is generally less than the number of iterations used during training. $K_{\text{mix}}=250$ was used for the DTM (see Appendix E.E.4), while the mixing time measured in Fig. 2 was used for the MEBM.

This model is approximate, but it captures the underlying physics of a real device and provides a reasonable order-of-magnitude estimate of the actual energy consumption. Generally, given the same transistor process we used for our RNG and some reasonable selections for other free parameters of the model, we can estimate $E_{\text{cell}}\approx 2\;\text{fJ}$. See Appendix E for an exhaustive derivation of this model.

We use a simple model for the energy consumption of the GPU that underestimates the actual values. We compute the total number of floating-point operations (FLOPs) required to generate a sample from the trained model and divide that by the FLOP/joule specification given by the manufacturer. See Appendix F for further discussion.

Figure 5: Detailed results on the Fashion-MNIST dataset. (a) Images generated by a denoising model. Here, to achieve better-looking images, several binary variables were combined to represent a single grayscale pixel. The noisiness of the grayscale levels is an artifact of our embedding method; see Appendix I. (b) An experiment showing how DTMs are more stable to train than MEBMs. Complementing DTMs with the ACP completely stabilizes training. For the DTMs, the maximum $r_{yy}[K]$ value over all the layers is shown. (c) The effect of scaling EBM complexity on DTM performance. The grid size $L$ was modified to change the number of latent variables compared to the (fixed) number of data variables. Generally, EBM layers with more connectivity and longer allowed mixing times can utilize more latent variables and, therefore, achieve higher performance.

## IV Training DTMs

The EBMs used in the experiments presented in Fig. 1 were trained by applying the standard Monte Carlo estimator for the gradients of EBMs [59] to Eq. (4), which yields

$\displaystyle\begin{split}\nabla_{\theta}\mathcal{L}_{DN}(\theta)\!=\!\sum_{t=1}^{T}\mathbb{E}_{Q(x_{t-1},x_{t})}\bigg[&\mathbb{E}_{P_{\theta}(z_{t-1}|x_{t-1},x_{t})}\left[\nabla_{\theta}\mathcal{E}^{m}_{t-1}\right]\\
-&\mathbb{E}_{P_{\theta}(x_{t-1},z_{t-1}|x_{t})}\left[\nabla_{\theta}\mathcal{E}^{m}_{t-1}\right]\bigg].\end{split}$

(14)

Notably, each term in the sum over $t$ can be computed independently. To estimate either term in Eq. (14), first, sample tuples $(x_{t-1},x_{t})$ from the forward process $Q(x_{t-1},x_{t})$. Then, for each of these tuples, clamp the reverse process EBM to the sampled values appropriately and use a time average over $K$ iterations of Gibbs sampling to estimate the inner expectation value. Averaging the result over the tuples yields the desired gradient estimate.

It should be noted that the DTCA allows our EBMs to have finite and short mixing times, which enables sufficient sampling iterations to be used to achieve nearly unbiased estimates of the gradient. Unbiased gradient estimates are not possible for MEBMs in most cases due to their long mixing times [60].

A well-trained denoising model generates new examples that resemble the training data by incrementally pulling them out of noise; the outputs of an 8-step denoising model trained on the Fashion-MNIST dataset are shown in Fig. 5 (a). At the final time $T$, the images are random bits. Structure begins to emerge as the chain progresses, ultimately resulting in clean images at time $t=0$.

DTMs alleviate the training instability that is fundamental to MEBMs. The parameters of MEBMs are usually initialized using a strategy that results in an easy-to-sample-from energy landscape [61]. For this reason, in the early stages of training, sampling from Eq. (1) is possible, and the gradient estimates produced using Eq. (14) are unbiased. However, as these gradients are followed, the MEBM is reshaped according to the data distribution and begins to become complex and multimodal. This induced multimodality greatly increases the sampling complexity of the distribution, causing samples to deviate from equilibrium. Gradients computed using non-equilibrium samples do not necessarily point in a meaningful direction, which can halt or, in some cases, even reverse the training process.

This instability in MEBMs leads to unpredictable training dynamics that can be sensitive to implementation details. An example of the training dynamics for several different types of models is shown in Fig. 5 (b). The top plot displays the quality of images generated during training, while the bottom plot shows a measure of the sampler’s mixing. Image quality is measured using the FID metric, and mixing quality is measured using normalized autocorrelation $r_{yy}$ (see Appendix G). The lower plot in Fig. 5 (b) shows the autocorrelation at a delay equal to the total number of sampling iterations used to estimate the gradients during training. Generally, if $r_{yy}$ is close to 1, gradients were estimated using far-from-equilibrium samples and were likely of low quality. If it is close to zero, the samples should be close to equilibrium and produce high-quality gradient estimates. See Appendix G for further discussion.

The destabilizing effect of non-equilibrium sampling is apparent from the blue curves in Fig. 5 (b). At the beginning of training, both quality and $r_{yy}$ increase, indicating that the multimodality of the data is being imprinted on the model. As training progresses and the energy landscape becomes more rugged, $r_{yy}$ becomes so large that the quality of the gradient starts to decline, resulting in a plateau and, ultimately, a degradation of the model’s quality.

Denoising alone significantly stabilizes training. Because the transformation carried out by each layer is simpler, the distribution that the model must learn is less complex and, therefore, easier to sample from. The orange curve in Fig. 5 (b) shows the training dynamics for a typical denoising model. The autocorrelation and performance remain good for much longer than the MEBM.

As training progresses, the DTM eventually becomes unstable, which can be attributed to the development of a complex energy landscape among the latent variables. To combat this, we modify the training procedure to penalize models that mix poorly. We add a term to the loss function that nudges the optimization towards a distribution that is easy to sample from, i.e.,

$\mathcal{L}^{TC}_{t}=\mathbb{E}_{Q(x^{t})}\left[D\left(\prod_{i=1}^{M}P_{\theta}(s^{t-1}_{i}|x^{t})\middle\|P_{\theta}(s^{t-1}|x^{t})\right)\right],$

(15)

where $s^{t-1}=(x^{t-1},z^{t-1})$ and $x^{t-1}_{i}$ indicates the $i^{\text{th}}$ of the $M$ variables in $x^{t-1}$. This term penalizes the distance between the learned conditional distribution and a factorized distribution with identical marginals and is a form of total correlation penalty [62]. See Appendices H.H.2 and M for further discussion of this penalty and its relationship to mixing time and sampling effort.

The total loss function is the sum of Eq. (4) and this total correlation penalty:

$\mathcal{L}=\mathcal{L}_{DN}+\sum_{t=1}^{T}\lambda_{t}\mathcal{L}^{TC}_{t}.$

(16)

The parameters $\lambda_{t}$ control the relative strength of the total correlation penalty for each step in the reverse process.

We use an Adaptive Correlation Penalty (ACP) to set the $\lambda_{t}$ as large as necessary to keep sampling tractable for each layer. During training, we periodically measure the autocorrelations of each learned conditional at a delay equal to the number of sampling iterations used during gradient estimation. If the autocorrelation for the $j^{\text{th}}$ layer is close to zero, $\lambda_{j}$ is decreased, and vice versa.

Our closed-loop control of the correlation penalty strengths is crucial, allowing us to maximize the expressivity of the EBMs while maintaining stable training. The green curves in Fig. 5 (b) show an example of training dynamics under this closed-loop control policy. Model quality increases monotonically, and the autocorrelation stays small throughout training. This closed-loop control of the correlation penalty was employed during the training of most models used to produce the results in this article, including those shown in Fig. 1. Further analysis of the ACP and its effect on mixing is given in Appendices H.H.2 and M.

Generally, the performance of DTMs improves as their size increases. As shown in Fig. 1, increasing the depth of the DTM from 2 to 8 substantially improves the quality of generated images. As shown in Fig. 5 (c), increasing the width, degree, and allowed mixing time of the EBMs in the chain also generally improves performance.

However, some subtleties prevent this specific EBM topology from being scaled indefinitely. The top plot in Fig. 5 (c) shows that scaling the number of latent variables (with fixed allowed mixing time) only improves performance if the connectivity of the graph is also scaled; otherwise, performance can decrease. This dependence makes sense, as increasing the number of latent variables in this way increases the depth of the Boltzmann machine, which is known to make sampling more difficult. Beyond a certain point, increasing the model’s ability to express complex energy landscapes may render it unable to learn, given the allowed mixing time of $K\approx 1000$. This same effect is shown in the bottom plot of Fig. 5 (c), which demonstrates that larger values of $K$ are required to support wider models while holding connectivity constant. Further study of how performance scales with sampling time $K$ and the number of denoising steps $T$ is provided in Appendix M.

In general, it would be naive to expect that a hardware-efficient EBM topology can be scaled in isolation to model arbitrarily complex datasets. For example, there is no good reason why a connectivity pattern that is convenient from a wire-routing perspective would also be well suited to represent the correlation structure of a complex real-world dataset.

## V Hybrid Thermodynamic-Deterministic Machine Learning

The core doctrine of modern machine learning is the relentless scaling of models as a means of solving ever-harder problems. Models that utilize probabilistic computers may be similarly scaled to enhance their capabilities beyond the relatively simple dataset considered in this work so far.

However, we hypothesize that the correct way to scale probabilistic machine learning hardware systems is not in isolation but rather as a component in a larger hybrid thermodynamic-deterministic machine learning (HTDML) system. Such a hybrid system integrates probabilistic hardware with more traditional machine learning accelerators. This hybrid approach is particularly important for moving beyond binarized grayscale datasets such as Fashion-MNIST toward richer, higher-dimensional data.

A hybrid approach is sensible because there is no a priori reason to believe that a probabilistic computer should handle every part of a machine learning problem, and sometimes a deterministic processor is likely a better tool for the job.

The goal of HTDML is to design practical machine learning systems that minimize the energy used to achieve desired modeling fidelity on a particular task. This efficiency will be achieved through a cross-disciplinary effort that eschews the software/hardware abstraction barrier to design computers that respect physical constraints and leverage each type of hardware where it is most effective.

For example, more rigorous methods of embedding data into hardware EBMs will need to be developed to go beyond the relatively simple datasets considered here. Indeed, binarization is not viable in general, and embedding into richer types of variables (such as categorical) at the probabilistic hardware level is not particularly efficient or principled. Instead, one may try a hybrid (HTDML) approach where a small neural network (the deterministic part) learns to embed the data into a binary latent space and a DTM (the thermodynamic part) can then be trained inside this binary space. A similar approach has been very beneficial in the context of diffusion models [55], to the point that now many state-of-the-art diffusion models operate in the latent space of a pre-trained VAE.

We show the results of a quick initial attempt at such hybrid models in Fig. 6. Here, we train a small neural network to embed the CIFAR-10 dataset [63] into a binary DTM. The embedding network was trained using an autoencoder loss to binarize the data, which was then used to train a DTM. The decoder of the embedding network was then trained further using a GAN objective to increase the quality of the generated images. This training procedure is described in further detail in Appendix J. Example CIFAR-10 images generated by our model can be found in Appendix N.

Despite the overhead of the embedding neural network, this primitive hybrid model is efficient. As shown in the figure, to achieve equivalent performance with a purely NN-based GAN, the deterministic part of that GAN would need to have roughly ten times more parameters than the deterministic part of our hybrid model. Informally, one might say that therefore the DTM holds about 90% of the expressivity of our model while the neural network accounts for only about 10% of the parameters.

We should again stress that this is just a naive first attempt at a hybrid model, and we believe that further research into hybrid thermodynamic–deterministic models can lead to even more significant efficiency gains and scale this approach to larger tasks. For example, one major flaw of the embedding procedure employed in Fig. 6 is that the autoencoder and DTM are not jointly trained, which means that the embedding learned by the autoencoder may not be well-suited to the way information can flow in the DTM, given its limited connectivity. Finding a good way to jointly train them seems like a promising future research direction.

Figure 6: Embedding data into a DTM using a neural network. Here, we show the results of using a simple embedding model in combination with a DTM. The DTM is trained to generate CIFAR-10 images and achieves performance parity with a traditional GAN using a $\sim 10\times$ smaller deterministic neural network in terms of parameter count.

## VI Conclusion

In this paper, we have given an early view of how one might design generative machine learning algorithms and hardware jointly for thermodynamic probabilistic computers. At the modeling level, we introduced Denoising Thermodynamic Models (DTMs), which repurpose hardware EBMs as denoising steps rather than monolithic models of the data distribution and thereby avoid the mixing–expressivity tradeoff that limits monolithic EBMs. At the hardware level, we proposed the Denoising Thermodynamic Computer Architecture (DTCA), which implements DTMs using sparse, locally connected Boltzmann machines driven by an all-transistor RNG with a tunable bias and short autocorrelation time. By combining these ingredients with an adaptive correlation-penalty training procedure, we estimate that a DTCA device could match the performance of GPU-based generative models on binarized Fashion-MNIST while using roughly four orders of magnitude less energy per generated sample.

It is important to note that the experiments presented in this paper were done using simulations of thermodynamic hardware, running on a classical computer, which substantially limited the maximum size of the thermodynamic model we could represent. Specifically, the largest DTM shown in Fig. 1 uses only around 50,000 nodes in total, which is much smaller than what we expect the capacity of early DTCA chips will be. In fact, based on the size of our RNG, it can be estimated that $\sim 10^{6}$ sampling cells could be fit into a $6\times 6\;\text{µm}$ chip (see Appendix K). Furthermore, measurements of our RNG suggest that early DTCA chips will be about two to three orders of magnitude faster than the simulations used in this article. As shown in fig. 17, using more Gibbs steps during training and inference as well as using more denoising steps both increase model performance (albeit with diminishing returns). Furthermore, as shown in fig. 5 (c, bottom), as the model gets larger, increasing the number of Gibbs steps has a larger impact on performance. Realizing large-scale probabilistic computers using advanced transistor processes [64, 65, 66] will therefore both increase the capabilities of the DTM algorithm presented here and substantially speed up future research into other thermodynamic algorithms. The present work should thus be viewed as establishing a qualitative scaling picture and design template rather than as an optimized end-point.

Given the gap between the size of our models and the capabilities of a potential hardware device, a natural question to study is how these probabilistic models can be scaled beyond the obvious approaches considered here. This scaling likely corresponds to developing architectures that fuse multiple EBMs to implement each step in the reverse process. One possible approach is to construct software-defined graphical models of EBMs that enable non-local information routing, which could alleviate some of the issues associated with a fixed and local interaction structure. Such research would go hand-in-hand with HTDML, since classical neural networks could be used to learn an embedding that hierarchically distributes the generative task between several EBMs in a way similar to nVAE [67] or StyleGAN [68]. Our preliminary CIFAR-10 experiments already show that pairing a relatively small deterministic front-end with a DTM back-end can offload most of the generative burden onto the thermodynamic component.

To address the current unavailability of probabilistic hardware, we have open-sourced a software library [69] that enables XLA-accelerated [70] simulation of hardware EBMs. This library is written in JAX [71] and automates the complex slicing operations that enable hardware EBM sampling. We also provide additional code that wraps this library to implement the specific experiments presented in this article [72]. By making these tools available, we aim to lower the barrier for others to explore alternative thermodynamic algorithms, hardware topologies, and hybrid architectures, and to stress-test and refine the DTCA design in a broader range of applications.

In short, DTMs and the DTCA provide a concrete path toward generative models and hardware that are co-designed for thermodynamic probabilistic computation, rather than retrofitted to existing digital accelerators.

## VII Declarations

### VII.1 Data Availability and Code Availabilty

The code which reproduces our results and data is available at github.com/pschilliOrange/dtm-replication.

### VII.2 Acknowledgements

This research was funded by Extropic Corp.

### VII.3 Author Contributions

AJ and TM contributed equally, with TM doing most of the writing and energy estimation work, whereas AJ contributed most to the algorithms for training and evaluating the models presented. OL evaluated the performance of competitive models that we were comparing against. AG helped design some of the mentioned integrated circuits. PS helped with some experiments, and formatted the research code (which was published on GitHub) to be easy to understand and use. IC advised TM at the outset of this project. GV provided suggestions at the idea stage.

### VII.4 Competing Interests

All authors are part of Extropic corp., which produces and aims to sell products using some of the technologies described in the paper.

## References

- [1] A. A. Chien, GenAI: Giga$$$, TeraWatt-Hours, and GigaTons of CO2, Commun. ACM 66, 5 (2023). 
- [2] D. D. Stine, The Manhattan Project, the Apollo Program, and Federal Energy Technology R&D Programs: A Comparative Analysis, Report RL34645 (Congressional Research Service, Washington, D.C., 2009). 
- [3] J. Aljbour, T. Wilson, and P. Patel, Powering Intelligence: Analyzing Artificial Intelligence and Data Center Energy Consumption, EPRI White Paper no. 3002028905 (2024). 
- [4] Y. Li, D. Choi, J. Chung, N. Kushman, J. Schrittwieser, R. Leblond, T. Eccles, J. Keeling, F. Gimeno, A. D. Lago, T. Hubert, P. Choy, C. de Masson d’Autume, I. Babuschkin, X. Chen, P.-S. Huang, J. Welbl, S. Gowal, A. Cherepanov, J. Molloy, D. J. Mankowitz, E. S. Robson, P. Kohli, N. de Freitas, K. Kavukcuoglu, and O. Vinyals, Competition-level code generation with AlphaCode, Science 378, 1092 (2022). 
- [5] D. M. Katz, M. J. Bommarito, S. Gao, and P. Arredondo, GPT-4 passes the bar exam, Philos. Trans. R. Soc. A 382, 20230254 (2024). 
- [6] H. Nori, N. King, S. M. McKinney, D. Carignan, and E. Horvitz, Capabilities of gpt-4 on medical challenge problems, arXiv [cs.CL] (2023). 
- [7] S. Noy and W. Zhang, Experimental evidence on the productivity effects of generative artificial intelligence, Science 381, 187 (2023). 
- [8] E. Brynjolfsson, D. Li, and L. Raymond, Generative AI at work, Q. J. Econ. 10.1093/qje/qjae044 (2025). 
- [9] S. Peng, E. Kalliamvakou, P. Cihon, and M. Demirer, The impact of AI on developer productivity: Evidence from GitHub Copilot, arXiv [cs.SE] (2023). 
- [10] A. Bick, A. Blandin, and D. J. Deming, The rapid adoption of generative ai, Tech. Rep. (National Bureau of Economic Research, 2024). 
- [11] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, L. u. Kaiser, and I. Polosukhin, Attention is all you need, in Advances in Neural Information Processing Systems, Vol. 30, edited by I. Guyon, U. V. Luxburg, S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan, and R. Garnett (Curran Associates, Inc., 2017). 
- [12] A. Coates, B. Huval, T. Wang, D. J. Wu, A. Y. Ng, and B. Catanzaro, Deep learning with cots hpc systems, in Proceedings of the 30th International Conference on International Conference on Machine Learning - Volume 28, ICML’13 (JMLR.org, 2013) p. III–1337–III–1345. 
- [13] K. Chellapilla, S. Puri, and P. Simard, High Performance Convolutional Neural Networks for Document Processing, in Tenth International Workshop on Frontiers in Handwriting Recognition, edited by G. Lorette, Université de Rennes 1 (Suvisoft, La Baule (France), 2006). 
- [14] S. Hooker, The hardware lottery, Commun. ACM 64, 58–65 (2021). 
- [15] S. Ambrogio, P. Narayanan, A. Okazaki, A. Fasoli, C. Mackin, K. Hosokawa, A. Nomura, T. Yasuda, A. Chen, A. Friz, et al., An analog-AI chip for energy-efficient speech recognition and transcription, Nature 620, 768 (2023). 
- [16] S. Bandyopadhyay, A. Sludds, S. Krastanov, R. Hamerly, N. Harris, D. Bunandar, M. Streshinsky, M. Hochberg, and D. Englund, Single-chip photonic deep neural network with forward-only training, Nat. Photon. 18, 1335 (2024). 
- [17] H. A. Gonzalez, J. Huang, F. Kelber, K. K. Nazeer, T. Langer, C. Liu, M. Lohrmann, A. Rostami, M. Schone, B. Vogginger, et al., SpiNNaker2: A large-scale neuromorphic system for event-based and asynchronous machine learning, arXiv [cs.ET] (2024). 
- [18] S. B. Shrestha, J. Timcheck, P. Frady, L. Campos-Macias, and M. Davies, Efficient Video and Audio Processing with Loihi 2, in ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) (2024) pp. 13481–13485. 
- [19] Y. Song and S. Ermon, Generative modeling by estimating gradients of the data distribution, in Advances in Neural Information Processing Systems, Vol. 32, edited by H. Wallach, H. Larochelle, A. Beygelzimer, F. d'Alché-Buc, E. Fox, and R. Garnett (Curran Associates, Inc., 2019). 
- [20] M. Janner, Y. Du, J. Tenenbaum, and S. Levine, Planning with Diffusion for Flexible Behavior Synthesis, in International Conference on Machine Learning (PMLR, 2022) pp. 9902–9915. 
- [21] T. Conte, E. DeBenedictis, N. Ganesh, T. Hylton, J. P. Strachan, R. S. Williams, A. Alemi, L. Altenberg, G. Crooks, J. Crutchfield, et al., Thermodynamic computing, arXiv [cs.CY] (2019). 
- [22] H. Xiao, K. Rasul, and R. Vollgraf, Fashion-MNIST: a novel image dataset for benchmarking machine learning algorithms, arXiv [cs.LG] (2017). 
- [23] M. Heusel, H. Ramsauer, T. Unterthiner, B. Nessler, and S. Hochreiter, GANs trained by a two time-scale update rule converge to a local Nash equilibrium, in Advances in Neural Information Processing Systems, Vol. 30, edited by I. Guyon, U. V. Luxburg, S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan, and R. Garnett (Curran Associates, Inc., 2017). 
- [24] D. P. Kingma and M. Welling, Auto-Encoding Variational Bayes (2022). 
- [25] I. J. Goodfellow, J. Pouget-Abadie, M. Mirza, B. Xu, D. Warde-Farley, S. Ozair, A. Courville, and Y. Bengio, Generative adversarial nets, in Advances in Neural Information Processing Systems, Vol. 27, edited by Z. Ghahramani, M. Welling, C. Cortes, N. Lawrence, and K. Weinberger (Curran Associates, Inc., 2014). 
- [26] J. Sohl-Dickstein, E. Weiss, N. Maheswaranathan, and S. Ganguli, Deep Unsupervised Learning using Nonequilibrium Thermodynamics, in Proceedings of the 32nd International Conference on Machine Learning, Proceedings of Machine Learning Research, Vol. 37, edited by F. Bach and D. Blei (PMLR, Lille, France, 2015) pp. 2256–2265. 
- [27] N. S. Singh, K. Kobayashi, Q. Cao, K. Selcuk, T. Hu, S. Niazi, N. A. Aadit, S. Kanai, H. Ohno, S. Fukami, et al., CMOS plus stochastic nanomagnets enabling heterogeneous computers for probabilistic inference and learning, Nat. Commun. 15, 2685 (2024a). 
- [28] C. Pratt, K. Ray, and J. Crutchfield, Dynamical Computing on the Nanoscale: Superconducting Circuits for Thermodynamically-Efficient Classical Information Processing (2023). 
- [29] G. Wimsatt, O.-P. Saira, A. B. Boyd, M. H. Matheny, S. Han, M. L. Roukes, and J. P. Crutchfield, Harnessing fluctuations in thermodynamic computing via time-reversal symmetries, Phys. Rev. Res. 3, 033115 (2021). 
- [30] S. H. Adachi and M. P. Henderson, Application of Quantum Annealing to Training of Deep Neural Networks (2015). 
- [31] B. Sutton, K. Y. Camsari, B. Behin-Aein, and S. Datta, Intrinsic optimization using stochastic nanomagnets, Sci. Rep. 7, 44370 (2017). 
- [32] R. Faria, K. Y. Camsari, and S. Datta, Low-Barrier Nanomagnets as p-Bits for Spin Logic, IEEE Magn. Lett. 8, 1 (2017). 
- [33] S. Niazi, S. Chowdhury, N. A. Aadit, M. Mohseni, Y. Qin, and K. Y. Camsari, Training deep Boltzmann networks with sparse Ising machines, Nat. Electron. 7, 610 (2024). 
- [34] W. A. Borders, A. Z. Pervaiz, S. Fukami, K. Y. Camsari, H. Ohno, and S. Datta, Integer factorization using stochastic magnetic tunnel junctions, Nature 573, 390 (2019). 
- [35] N. S. Singh, K. Kobayashi, Q. Cao, K. Selcuk, T. Hu, S. Niazi, N. A. Aadit, S. Kanai, H. Ohno, S. Fukami, et al., CMOS plus stochastic nanomagnets enabling heterogeneous computers for probabilistic inference and learning, Nat. Commun. 15, 2685 (2024b). 
- [36] M. M. H. Sajeeb, N. A. Aadit, S. Chowdhury, T. Wu, C. Smith, D. Chinmay, A. Raut, K. Y. Camsari, C. Delacour, and T. Srimani, Scalable connectivity for Ising machines: Dense to sparse, Phys. Rev. Appl. 24, 014005 (2025). 
- [37] Y. Du and I. Mordatch, Implicit generation and modeling with energy based models, in Advances in Neural Information Processing Systems, Vol. 32, edited by H. Wallach, H. Larochelle, A. Beygelzimer, F. d'Alché-Buc, E. Fox, and R. Garnett (Curran Associates, Inc., 2019). 
- [38] W. Lee, H. Kim, H. Jung, Y. Choi, J. Jeon, and C. Kim, Correlation free large-scale probabilistic computing using a true-random chaotic oscillator p-bit, Sci. Rep. 15, 8018 (2025). 
- [39] M. Horodynski, C. Roques-Carmes, Y. Salamin, S. Choi, J. Sloan, D. Luo, and M. Soljačić, Stochastic logic in biased coupled photonic probabilistic bits, Commun. Phys. 8, 31 (2025). 
- [40] M. A. Abeed and S. Bandyopadhyay, Low Energy Barrier Nanomagnet Design for Binary Stochastic Neurons: Design Challenges for Real Nanomagnets With Fabrication Defects, IEEE Magn. Lett. 10, 1 (2019). 
- [41] M. A. Abeed and S. Bandyopadhyay, Sensitivity of the Power Spectra of Thermal Magnetization Fluctuations in Low Barrier Nanomagnets Proposed for Stochastic Computing to In-Plane Barrier Height Variations and Structural Defects, SPIN 10, 2050001 (2020). 
- [42] J. L. Drobitch and S. Bandyopadhyay, Reliability and Scalability of p-Bits Implemented With Low Energy Barrier Nanomagnets, IEEE Magn. Lett. 10, 1 (2019). 
- [43] M. I. Jordan and T. M. Mitchell, Machine learning: Trends, perspectives, and prospects, Science 349, 255 (2015). 
- [44] Z. Ghahramani, Probabilistic machine learning and artificial intelligence, Nature 521, 452 (2015). 
- [45] G. Hinton, Boltzmann Machines: Constraint Satisfaction Networks that Learn, Carnegie-Mellon University. Department of Computer Science (Carnegie-Mellon University, Department of Computer Science, 1984). 
- [46] A. P. Dempster, N. M. Laird, and D. B. Rubin, Maximum likelihood from incomplete data via the EM algorithm, J. R. Stat. Soc. Ser. B (Methodol.) 39, 1 (1977). 
- [47] C. M. Bishop, Mixture density networks (1994). 
- [48] K. P. Murphy, Probabilistic Machine Learning: Advanced Topics (MIT Press, 2023) p. 499. 
- [49] D. Carbone, M. Hua, S. Coste, and E. Vanden-Eijnden, Efficient training of energy-based models using Jarzynski equality, Adv. Neural Inf. Process. Syst. 36, 52583 (2023). 
- [50] G. Desjardins, A. Courville, Y. Bengio, P. Vincent, O. Delalleau, et al., Parallel tempering for training of restricted Boltzmann machines, in Proceedings of the thirteenth international conference on artificial intelligence and statistics (MIT Press Cambridge, MA, 2010) pp. 145–152. 
- [51] J. Ho, C. Saharia, W. Chan, D. J. Fleet, M. Norouzi, and T. Salimans, Cascaded diffusion models for high fidelity image generation, J. Mach. Learn. Res. 23, 1 (2022). 
- [52] R. Rombach, A. Blattmann, D. Lorenz, P. Esser, and B. Ommer, High-resolution image synthesis with latent diffusion models, in Proceedings of the IEEE/CVF conference on computer vision and pattern recognition (2022) pp. 10684–10695. 
- [53] C. Saharia, W. Chan, S. Saxena, L. Li, J. Whang, E. L. Denton, K. Ghasemipour, R. Gontijo Lopes, B. Karagol Ayan, T. Salimans, J. Ho, D. J. Fleet, and M. Norouzi, Photorealistic text-to-image diffusion models with deep language understanding, in Advances in Neural Information Processing Systems, Vol. 35, edited by S. Koyejo, S. Mohamed, A. Agarwal, D. Belgrave, K. Cho, and A. Oh (Curran Associates, Inc., 2022) pp. 36479–36494. 
- [54] R. Gao, Y. Song, B. Poole, Y. N. Wu, and D. P. Kingma, Learning Energy-Based Models by Diffusion Recovery Likelihood, arXiv [cs.LG] (2021). 
- [55] P. Yu, S. Xie, X. Ma, B. Jia, B. Pang, R. Gao, Y. Zhu, S.-C. Zhu, and Y. N. Wu, Latent Diffusion Energy-Based Model for Interpretable Text Modelling, in International Conference on Machine Learning (PMLR, 2022) pp. 25702–25720. 
- [56] M. Xu, T. Geffner, K. Kreis, W. Nie, Y. Xu, J. Leskovec, S. Ermon, and A. Vahdat, Energy-based diffusion language models for text generation, arXiv [cs.CL] (2024). 
- [57] Y. Zhu, J. Xie, Y. N. Wu, and R. Gao, Learning Energy-Based Models by Cooperative Diffusion Recovery Likelihood, in The Twelfth International Conference on Learning Representations (2021). 
- [58] N. Freitas, G. Massarelli, J. Rothschild, D. Keane, E. Dawe, S. Hwang, A. Garlapati, and T. McCourt, Taming non-equilibrium thermal fluctuations in subthreshold CMOS circuits, Phys. Rev. Lett. (2025), Submitted. 
- [59] Y. Song and D. P. Kingma, How to train your energy-based models, arXiv [cs.LG] (2021). 
- [60] M. A. Carreira-Perpinan and G. Hinton, On contrastive divergence learning, in International workshop on artificial intelligence and statistics (PMLR, 2005) pp. 33–40. 
- [61] G. E. Hinton, A practical guide to training restricted Boltzmann machines, in Neural Networks: Tricks of the Trade: Second Edition (Springer, 2012) pp. 599–619. 
- [62] R. T. Chen, X. Li, R. B. Grosse, and D. K. Duvenaud, Isolating sources of disentanglement in variational autoencoders, Adv. Neural Inf. Process. Syst. 31 (2018). 
- [63] A. Krizhevsky and G. Hinton, Learning multiple layers of features from tiny images, Tech. Rep. 0 (University of Toronto, Toronto, Ontario, 2009). 
- [64] T. Sekigawa and Y. Hayashi, Calculated threshold-voltage characteristics of an XMOS transistor having an additional bottom gate, Solid-State Electron. 27, 827 (1984). 
- [65] S.-Y. Wu, C.-H. Chang, M. Chiang, C. Lin, J. Liaw, J. Cheng, J. Yeh, H. Chen, S. Chang, K. Lai, et al., A 3nm CMOS FinFlex™ platform technology with enhanced power efficiency and performance for mobile SoC and high performance computing applications, in 2022 International Electron Devices Meeting (IEDM) (IEEE, 2022) pp. 27–5. 
- [66] J. Liu, S. Mukhopadhyay, A. Kundu, S. Chen, H. Wang, D. Huang, J. Lee, M. Wang, R. Lu, S. Lin, Y. Chen, H. Shang, P. Wang, H. Lin, G. Yeap, and J. He, A Reliability Enhanced 5nm CMOS Technology Featuring 5th Generation FinFET with Fully-Developed EUV and High Mobility Channel for Mobile SoC and High Performance Computing Application, in 2020 IEEE International Electron Devices Meeting (IEDM) (2020) pp. 9.2.1–9.2.4. 
- [67] A. Vahdat and J. Kautz, NVAE: A deep hierarchical variational autoencoder (2021), arXiv:2007.03898 [stat.ML] . 
- [68] T. Karras, S. Laine, and T. Aila, A style-based generator architecture for generative adversarial networks (2019), arXiv:1812.04948 [cs.NE] . 
- [69] Extropic, thrml: Thermodynamic Hypergraphical Model Library (2025). 
- [70] A. Sabne, XLA : Compiling Machine Learning for Peak Performance (2020). 
- [71] J. Bradbury, R. Frostig, P. Hawkins, M. J. Johnson, C. Leary, D. Maclaurin, G. Necula, A. Paszke, J. VanderPlas, S. Wanderman-Milne, and Q. Zhang, JAX: composable transformations of Python+NumPy programs (2018). 
- [72] github.com/pschilliOrange/dtm-replication. 

## Appendix A List of Acronyms

| Acronym | Meaning |
| --- | --- |
| AI | Artificial Intelligence |
| ACP | Adaptive Correlation Penalty |
| DTM | Denoising Thermodynamic Model |
| DTCA | Denoising Thermodynamic Computer Architecture |
| EBM | Energy-Based Model |
| MEBM | Monolithic Energy-Based Model |
| FID | Fréchet Inception Distance |
| FLOP | Floating-Point Operation |
| GAN | Generative Adversarial Network |
| GPU | Graphics Processing Unit |
| HTDML | Hybrid Thermodynamic–Deterministic Machine Learning |
| LLM | Large Language Model |
| NN | Neural Network |
| PDK | Process Development Kit |
| RNG | Random-Number Generator |
| VAE | Variational Autoencoder |
| DDPM | Denoising Diffusion Probabilistic Model |

Table 1: Acronyms used throughout this work.

## Appendix B Denoising Diffusion Models 

Denoising diffusion models try to learn to time-reverse a random process that converts data into simple noise. Here, we will review some details on how these models work to support the analysis in the main text.

### B.1 Forward Processes

The forward process is a random process that is used to convert the data distribution into noise. This conversion into noise is achieved through a stochastic differential equation in the continuous-variable case and a Markov jump process in the discrete case.

#### B.1.1 Continuous Variables

In the continuous case, the typical choice of forward process is the Itô diffusion,

$dX(t)=-X(t)dt+\sqrt{2}\sigma dW$

(17)

where $X(t)$ is a length $N$ vector representing the state variable at time $t$, $\sigma$ is a constant, and $dW$ is a length $N$ vector of independent Wiener processes.

The transition kernel for a random process defines how the probability distribution evolves in time,

$Q_{t|0}(x^{\prime}|x)=\mathbb{P}(X(t)=x^{\prime}|X(0)=x)$

(18)

For the case of Eq. (17) the transition kernel is,

$Q_{t+s|s}(x^{\prime}|x)\propto e^{-\frac{1}{2}(x^{\prime}-\mu)^{T}\Sigma^{-1}(x^{\prime}-\mu)}$

(19)

$\mu=e^{-t}x$

(20)

$\Sigma=\sigma^{2}I\left(1-e^{-2t}\right)$

(21)

this solution can be verified by direct substitution into the corresponding Fokker-Planck equation. In the limit of infinite time, $\mu\to 0$ and $\Sigma\to\sigma^{2}I$. Therefore, the stationary distribution of this process is zero-mean Gaussian noise with a standard deviation of $\sigma$.

#### B.1.2 Discrete Variables

The stochastic dynamics of some discrete variable $X$ may be described by the Markov jump process,

$\frac{dQ_{t}}{dt}=\mathcal{L}Q_{t}$

(22)

where $\mathcal{L}$ is the generator of the dynamics, which is an $M\times M$ matrix that stores the transition rates between the various states. $Q_{t}$ is a length $M$ vector that assigns a probability to each possible state $X$ may take at time $t$.

The transition rate from the $i^{\text{th}}$ state to the $j^{\text{th}}$ state is given by the matrix element $\mathcal{L}\left[j,i\right]$, which here takes the particular form,

$\mathcal{L}\left[j,i\right]=\gamma\left(-(M-1)\delta_{j,i}+(1-\delta_{j,i})\right)$

(23)

where $\delta$ is used to indicate the Kronecker delta function. Eq. (23) describes a random process where the probability per unit time to jump between any two states is $\gamma$.

Since Eq. (22) is linear, the dynamics of $Q_{t}$ can be understood entirely via the eigenvalues and eigenvectors of $\mathcal{L}$,

$\mathcal{L}v_{k}=\lambda_{k}v_{k}$

(24)

Note that by symmetry of $\mathcal{L}$, we do not distinguish between right and left eigenvectors.

One eigenvector-eigenvalue pair $\left(v_{0},\lambda_{0}=0\right)$ corresponds to the unique stationary state of $\mathcal{L}$, with all entries of $v_{0}$ being equal to some constant (if normalized, then $v_{0}[j]=\frac{1}{M}$ for all $j$). The long-time dynamics of this MJP transform any initial distribution to a uniform distribution over all states.

The remaining eigenvectors are decaying modes associated with negative eigenvalues. These additional $M-1$ eigenvectors take the form,

$v_{j}[i]=-\delta_{i,0}+\delta_{i,j}$

(25)

$\lambda_{j}=-\gamma M$

(26)

where Eq. (25) and Eq. (26) are valid for $j\in[1,M-1]$. Therefore, all solutions to this MJP decay exponentially to the uniform distribution with rate $\gamma M$.

The time-evolution of $Q$ is given by the matrix exponential,

$Q_{t}=e^{\mathcal{L}t}Q_{0}.$

(27)

This matrix exponential is evaluated by diagonalizing $\mathcal{L}$,

$e^{\mathcal{L}t}=Pe^{Dt}P^{-1}$

(28)

where the columns of $P$ are the $M$ eigenvectors $v_{k}$ and $D$ is a diagonal matrix of the eigenvalues $\lambda_{k}$.

Using the solution for the eigenvalues and eigenvectors found above, we can solve for the matrix elements of $e^{\mathcal{L}t}$,

$e^{\mathcal{L}t}\left[j,i\right]=\delta_{i,j}\left(\frac{1+(M-1)e^{-\gamma Mt}}{M}\right)+(1-\delta_{i,j})\left(\frac{1-e^{-\gamma Mt}}{M}\right)$

(29)

Using this solution, we can deduce an exponential form for the matrix elements of $e^{\mathcal{L}t}$,

$e^{\mathcal{L}t}\left[j,i\right]=\frac{1}{Z(t)}e^{\Gamma(t)\delta_{i,j}}$

(30)

$\Gamma(t)=\ln{\left(\frac{1+(M-1)e^{-\gamma t}}{1-e^{-\gamma t}}\right)}$

(31)

$Z(t)=\frac{M}{1-e^{-\gamma t}}$

(32)

Now consider a process in which each element of the vector of $N$ discrete variables $X$ undergoes the dynamics described by Eq. (22) independently. In that case, the differential equation describing the dynamics of the joint distribution $Q_{t}$ is,

$\frac{dQ_{t}}{dt}=\sum_{k=1}^{N}\left(I_{1}\otimes\dots\otimes\mathcal{L}_{k}\otimes\dots I_{N}\right)Q_{t}$

(33)

where $I_{j}$ indicates the identity operator and $\mathcal{L}_{j}$ the operator from Eq. (23) acting on the subspace of the $j^{\text{th}}$ discrete variable.

The Kronecker product of the matrix exponentials gives the time-evolution of the joint distribution,

$e^{\mathcal{L}t}=\bigotimes_{k=1}^{N}e^{\mathcal{L}_{k}t}$

(34)

with the matrix elements,

$e^{\mathcal{L}t}[j,i]=\prod_{k=1}^{N}e^{\mathcal{L}_{k}t}[j_{k},i_{k}]$

(35)

where $j$ and $i$ are now vectors with $N$ elements, indexed as $i_{k}$ or $j_{k}$ respectively.

Using Eqs. (30) - (32), we can find an exponential form for the joint process transition kernel (as defined in Eq. (18)),

$Q_{t|0}(x^{\prime}|x)=\frac{1}{Z(t)}\exp{\left(\sum_{k=1}^{N}\Gamma_{k}(t)\delta_{x^{\prime}[k],x[k]}\right)}$

(36)

$Z(t)=\prod_{k=1}^{N}Z_{k}(t)$

(37)

$\Gamma_{k}(t)$ and $Z_{k}(t)$ are as given in Eqs. (31) and (32), with each dimension potentially having it’s own transition rate $\gamma_{k}$ and number of categories $M_{k}$.

### B.2 Reverse Processes

In general, a random process for some variable $X$ can be reversed using Bayes’ rule,

$Q_{t|t+\Delta t}(x^{\prime}|x)=\frac{Q_{t+\Delta t|t}(x|x^{\prime})Q_{t}(x^{\prime})}{Q_{t+\Delta t}(x)}$

(38)

where the conditionals are as defined in Eq. (18), and the marginals are,

$Q_{t}(x)=\mathbb{P}\left(X(t)=x\right)$

(39)

A differential equation that describes the reverse process can be found by analyzing Eq. (38) in the infinitesimal time limit. Specifically, defining a reversed time $t=T-s$ given some arbitrary endpoint $T$ and expanding Eq. (38) in $\Delta s$,

$Q_{T-s|T-(s-\Delta s)}(x^{\prime}|x)\approx\delta_{x,x^{\prime}}+\Delta s\>\mathcal{L}_{\text{rev}}(x^{\prime},x)$

(40)

where $\mathcal{L}_{\text{rev}}$ is the generator of the reverse process,

$\mathcal{L}_{\text{rev}}(x^{\prime},x)=\frac{Q_{T-s}(x^{\prime})}{Q_{T-s}(x)}\lim_{\Delta s\to 0}\left[\frac{d}{d\Delta s}Q_{T-(s-\Delta s)|T-s}(x|x^{\prime})\right]+\delta_{x,x^{\prime}}\left(\frac{1}{Q_{T-s}(x)}\frac{dQ_{T-s}(x)}{ds}\right)$

(41)

here, $\delta_{x,x^{\prime}}$ is used to indicate the Dirac delta function in the continuous case and the Kronecker delta in the discrete case.

If the dynamics of Q are linear and generated by $\mathcal{L}$ like Eq. (22), we can simplify,

$\lim_{\Delta s\to 0}\left[\frac{d}{d\Delta s}Q_{T-(s-\Delta s)|T-s}(x|x^{\prime})\right]=\mathcal{L}(x,x^{\prime})$

(42)

In this case, we can re-write Eq. (41) in the operator form,

$\mathcal{L}_{\text{rev}}=Q\mathcal{L}^{\dagger}Q^{-1}+Q^{-1}\frac{dQ}{ds}$

(43)

where $\mathcal{L}^{\dagger}$ is the adjoint operator to $\mathcal{L}$. For continuous variables, the adjoint operator is defined as,

$\int\psi_{2}\mathcal{L}\psi_{1}dx=\int\psi_{1}\mathcal{L}^{\dagger}\psi_{2}dx$

(44)

for any test functions $\psi_{1}$ and $\psi_{2}$. For discrete variables, $\mathcal{L}^{\dagger}=\mathcal{L}^{T}$.

#### B.2.1 Continuous variables

In the case that the forward process is an Itô diffusion, $\mathcal{L}$ is the generator for the corresponding Fokker-Planck equation,

$\mathcal{L}=-\sum_{i}\frac{\partial}{\partial x_{i}}f_{i}(x,t)+\frac{1}{2}\sum_{i,j}\frac{\partial}{\partial x_{i}}\frac{\partial}{\partial x_{j}}D_{ij}(t)$

(45)

where $D$ is a symmetric matrix, $D_{ij}=D_{ji}$ that does not depend on $x$.

Using Eq. (44) and integration by parts, it can be shown that the adjoint operator is,

$\mathcal{L}^{\dagger}=\sum_{i}f_{i}\frac{\partial}{\partial x_{i}}+\frac{1}{2}\sum_{i,j}D_{ij}\frac{\partial}{\partial x_{i}}\frac{\partial}{\partial x_{i}}$

(46)

By directly substituting Eq. (46) into Eq. (43) and simplifying, $\mathcal{L}_{\text{rev}}$ can be reduced to,

$\mathcal{L}_{\text{rev}}=\sum_{i}\frac{\partial}{\partial x_{i}}g_{i}+\frac{1}{2}\sum_{i,j}\frac{\partial}{\partial x_{i}}\frac{\partial}{\partial x_{j}}D_{ij}$

(47)

with the drift vector $g$,

$g_{i}(x,t)=f_{i}(x,t)-\frac{1}{Q_{t}(x)}\sum_{j}\frac{\partial}{\partial x_{j}}\left[D_{ij}(x,t)Q_{t}(x)\right]$

(48)

If $\Delta t$ is chosen to be sufficiently small, Eq. (48) can be linearized and the transition kernel is Gaussian,

$Q_{t|t+\Delta t}(x^{\prime}|x)\propto\exp{\left(-\frac{1}{2}(x-\mu)^{T}\Sigma^{-1}(x-\mu)\right)}$

(49)

$\mu=x+\Delta t\>g_{i}(x,t)$

(50)

$\Sigma=\Delta t\>D(t)$

(51)

Therefore, one can build a continuous diffusion model with arbitrary approximation power by working in the small $\Delta t$ limit and approximating the reverse process using a Gaussian distribution with a neural network defining the mean vector [1, 2].

#### B.2.2 Discrete variables

In a discrete diffusion model, $\mathcal{L}$ is given by Eq. (33). This tensor product form for $\mathcal{L}$ guarantees that $\mathcal{L}(x^{\prime},x)=0$ for any vectors $x^{\prime}$ and $x$ that have a Hamming distance greater than one (which means they have at least $N-1$ matching elements). As such, in discrete diffusion models, neural networks trained to approximate ratios of the data distribution $\frac{Q_{T-s}(x^{\prime})}{Q_{T-s}(x)}$ for neighboring $x^{\prime}$ and $x$ can be used to implement an arbitrarily good approximation to the actual reverse process [3].

### B.3 The Diffusion Loss

As discussed in the main text, a diffusion model is trained by minimizing the distributional distance between the joint distributions of the forward process $Q_{0,\dots,T}$ and our learned approximation to the reverse process $P_{0,\dots,T}^{\theta}$,

$\mathcal{L}_{DN}(\theta)=D\left(Q_{0,\dots,T}(\cdot)||P^{\theta}_{0,\dots,T}(\cdot)\right)$

(52)

the Markovian nature of $Q$ can be taken advantage of to simplify Eq. (52) into a layerwise form,

$\mathcal{L}_{DN}(\theta)+C=-\sum_{t=1}^{T}\mathbb{E}_{Q(x_{t-1},x_{t})}\left[\log{\left(P_{\theta}(x_{t-1}|x_{t}\right)}\right]$

(53)

where $C$ does not depend on $\theta$. For denoising algorithms that operate in the infinitesimal limit, the simple form of $P_{\theta}$ allows for $\mathcal{L}_{DN}$ and its gradients to be computed exactly.

#### B.3.1 A Monte-Carlo gradient estimator

In the case where $P_{\theta}\left(x^{t-1}|x^{t}\right)$ is an EBM, there exists no simple closed-form expression for $\nabla_{\theta}\mathcal{L}_{DN}(\theta)$. In that case, one must employ a Monte Carlo estimator to approximate the gradient. This estimator can be derived directly by taking the gradient of Eq. (53),

$\nabla_{\theta}\mathcal{L}_{DN}(\theta)=-\sum_{t=1}^{T}\mathbb{E}_{Q(x^{t-1},x^{t})}\left[\nabla_{\theta}\log{\left(P_{\theta}(x^{t-1}|x^{t})\right)}\right]$

(54)

If we have an EBM parameterization for $P_{\theta}\left(x^{t-1}|x^{t}\right)$ this may be simplified further. Specifically, given the latent variable from Eq. 8 in the main text, the gradient of log-likelihood may be simplified to,

$\nabla_{\theta}\log{\left(P_{\theta}(x^{t-1}|x^{t})\right)}=\mathbb{E}_{P_{\theta}(x^{t-1},z^{t-1}|x^{t})}\left[\nabla_{\theta}\mathcal{E}^{m}_{t-1}\right]-\mathbb{E}_{P_{\theta}(z^{t-1}|x^{t-1},x^{t})}\left[\nabla_{\theta}\mathcal{E}^{m}_{t-1}\right]$

(55)

Inserting this into Eq. (54) yields the final result given in Eq. 14 in the article.

### B.4 Simplification of the Energy Landscape

As the forward process timestep is made smaller, the energy landscape of the EBM-based approximation to the reverse process becomes simpler. A simple 1D example serves as a good demonstration of this concept. Consider the marginal energy function,

$\mathcal{E}_{t-1}^{\theta}\left(x_{t-1}\right)=\left(x_{t-1}^{2}-1\right)^{2}$

(56)

and a forward process energy function that corresponds to Gaussian diffusion (Eq. (17)),

$\mathcal{E}_{t-1}^{f}\left(x_{t-1},x_{t}\right)=\lambda\left(\frac{x_{t-1}}{x_{t}}-1\right)^{2}$

(57)

The parameter $\lambda$ scales inversely with the size of the forward process timestep; that is, $\lim\limits_{\Delta t\to 0}\lambda=\infty$.

The reverse process conditional energy landscape is then $\mathcal{E}_{t-1}^{\theta}+\mathcal{E}_{t-1}^{f}$. The effect of $\lambda$ on this is shown in Fig. 7.

Figure 7: Conditioning of the energy landscape As $\lambda$ is increased, the energy landscape is reshaped from a strongly bimodal distribution towards a simple Gaussian centered at $x_{t}=-0.5$. The latter is much easier to sample from.

The energy landscape is bimodal at $\lambda=0$ and gradually becomes distorted towards an unimodal distribution centered at $x_{t}$ as $\lambda$ increases. This reshaping is intuitive, as shortening the forward process timestep should more strongly constrain $x_{t-1}$ to $x_{t}$.

### B.5 Conditional Generation

The denoising framework can be adapted for conditional generation tasks, such as generating MNIST digits given a specific class label. In principle, this is very simple: we concatenate the target (in our case, the images) and a one-hot encoding of the labels into a contiguous binary vector and treat that whole thing as our training data on which we train the denoising model as described above.

In this case, the visible nodes of the Boltzmann machine are partitioned into "pixel nodes" $V_{X}$ and "label nodes" $V_{L}$. All visible nodes come in pairs of input and output nodes (drawn in blue and green resp. in Fig. 3 in the main paper body and Fig. 9 below), so the set of visible nodes now consists of $V^{\text{in}}_{X},V^{\text{out}}_{X},V^{\text{in}}_{L},$ and $V^{\text{out}}_{L}$.

The training procedure works the same way as before, just using this label-augmented data. We obtain the noised training images $X_{n}$ and labels $L_{n}$ by noising each entry of $X_{0}$ and $L_{0}$ resp. independently using the forward process described in subsection B.1.2. Then we train the $n$ th step model $P_{\theta_{n}}\big(V^{\text{out}}_{X}=x,V^{\text{out}}_{L}=l\,|\,V^{\text{in}}_{X}=x^{\prime},V^{\text{in}}_{L}=l^{\prime}\big)$ to approximate (in terms Kullback-Leibler divergence) the distribution $\mathbb{P}\big(X_{n}=x,L_{n}=l\,|\,X_{n+1}=x^{\prime},L_{n+1}=l^{\prime}\big)$.

At inference time, we have two cases:

- •

Unconditional inference proceeds as with regular denoising. We pass the pixel and label values backward through all the step models, and at the end, we record the pixel values.
- •

For conditional generation we clamp all label output nodes $V^{\text{out}}_{L}$ in all step models to $l_{0}$ and sample $\widehat{X}_{n}\sim P_{\theta_{n}}\big(V^{\text{out}}_{X}=\cdot\,|\,V^{\text{in}}_{X}=\widehat{X}_{n+1},V^{\text{out}}_{L}=V^{\text{in}}_{L}=l_{0}\big)$, where $l_{0}$ is an unnoised label and $\widehat{X}_{n+1}$ is the output of $P_{\theta_{n+1}}$ (or uniform noise if $n=N$).

Note that all step models except $\theta_{0}$ will be trained on somewhat noised labels, so they might never have seen a pristine unnoised label during training (if there are 10 classes and five label repetitions, a strongly noised label has an approximately $10\times 2^{-50}$ chance of being a valid unnoised label). However, during conditional inference, the models will have their label nodes clamped to an unnoised label $l_{0}$, and they may not know how this should influence the generated image (and this problem would only be exacerbated if we clamped to a noised label instead).

This issue can be mitigated by using a rate $\gamma_{X}$ when noising image entries in the training data and a different rate $\gamma_{L}$ for noising label entries. Recall that the higher the $\gamma$, the noisier the data will become as $n$ increases.

We consider two extremes:

- •

If $\gamma_{L}\geq\gamma_{X}$, then we have the exact same problem as before.
- •

If $\gamma_{L}=0$, then the labels in the training data are a zero-temperature distribution. This low temperature can lead to freezing, potentially negating the benefits denoising could otherwise bring.

Experimentally, we observed that settings in the ranges $\gamma_{L}\in[0.1,0.3]$ and $\gamma_{X}\in[0.7,1.5]$ (for models with four to 12 steps) yielded good conditional generation performance while avoiding the freezing problem.

### B.6 Learning the marginal

If a DTM is trained to match the conditional distribution of the reverse process perfectly, the learned energy function $\mathcal{E}_{t-1}^{\theta}$ is the energy function of the true marginal distribution, that is, $\mathcal{E}_{t-1}^{\theta}(x)\propto\log Q(x^{t-1})$. To show this, we start by applying the Bayes’ rule to the learned reverse process conditional in the limit that it perfectly matches the true reverse process,

$\frac{Q(x^{t}|x^{t-1})Q(x^{t-1})}{Q(x^{t})}=\frac{1}{Z(\theta,x^{t})}e^{-\left(\mathcal{E}^{f}_{t-1}\left(x^{t-1},x^{t}\right)+\mathcal{E}^{\theta}_{t-1}\left(x^{t-1},\theta\right)\right)}$

(58)

defining the distribution,

$H(x^{t-1})=\frac{1}{Z(\theta)}\sum_{z^{t-1}}e^{-\mathcal{E}^{\theta}_{t-1}\left(x^{t-1},z^{t-1},\theta\right)}$

(59)

$Z(\theta)=\sum_{x^{t-1},z^{t-1}}e^{-\mathcal{E}^{\theta}_{t-1}\left(x^{t-1},z^{t-1},\theta\right)}$

(60)

extracting the forward process from the RHS of Eq. (58) and using Eq. (59),

$\frac{Q(x^{t-1})}{Q(x^{t})}=\frac{Z(\theta)Z}{Z(\theta,x^{t})}H(x^{t-1})$

(61)

Eq. (61) can easily be re-arranged into a form where the LHS depends only on $x^{t}$, and the RHS depends only on $x^{t-1}$. From this, we can deduce,

$\frac{Q(x^{t-1})}{H(x^{t-1})}=c$

(62)

from the fact that $Q$ and $H$ are both normalized, we can find that $c=1$, which establishes the desired equivalence.

## Appendix C Hardware accelerators for EBMs

In this work, we focus on a hardware architecture for EBMs that are naturally expressed as Probabilistic Graphical Models (PGMs). In a PGM-EBM, the random variables involved in the model map to the nodes of a graph, which are connected by edges that indicate dependence between variables.

PGMs form a natural basis for a hardware architecture because they can be sampled using a modular procedure that respects the graph’s structure. Specifically, the state of a PGM can be updated by iteratively stepping through each node of the graph and resampling one variable at a time, using only information about the current node and its immediate neighbors. Therefore, if a PGM is local, sparse, and somewhat heterogeneous, a piece of hardware can be built to efficiently sample from it that involves spatially arraying probabilistic sampling circuits that interact with each other cheaply via short wires.

This local PGM sampler represents a type of compute-in-memory approach, where the state of the sampling program is spatially distributed throughout the array of sampling circuitry. Since the sampling circuits only communicate locally, this type of computer will spend significantly less energy on communication than one built on a Von-Neumann-like architecture, which constantly shuttles data between compute and memory.

Formally, the algorithm that defines this modular sampling procedure for PGMs is called Gibbs sampling. In Gibbs sampling, samples are drawn from the joint distribution $p(x_{1},x_{2},\dots,x_{N})$ by iteratively updating the state of each node conditioned on the current state of its neighbors. For the $i^{th}$ node, this means sampling from the distribution,

$x_{i}[t+1]\sim p(x_{i}|nb(x_{i})[t]).$

(63)

This procedure defines a Markov chain whose stationary distribution can be easily controlled by adjusting the conditional update distributions of each node (see the next section for an example). Starting from some random initialization, this iterative update must be applied potentially many times to all graph nodes before the Markov chain converges to the desired stationary distribution, allowing us to draw samples from it.

Figure 8: Chromatic Gibbs Sampling A schematic view of an abstract hardware accelerator for a simple EBM. Each of the model’s variables is assigned to a node. Each node is capable of receiving information from its neighbors and updating its state according to the appropriate conditional distribution. Since each node’s update distribution only depends on the state of its neighbors and because nodes of the same color do not neighbor each other, they can all be updated in parallel.

Gibbs sampling allows for any two nodes that are not neighbors to be updated in parallel, meaning that the state can be updated in batches corresponding to different color groups of the graph. For a more thorough explanation of how Gibbs sampling works, see [4].

Fig. 8 shows a simple example of a PGM with two color groups that would be amenable to Gibbs sampling. Since $x_{1}$ is only connected to $x_{2}$ and $x_{4}$, the update rule from Eq. (63) would take the form,

$x_{1}[t+1]\sim p(x_{1}|x_{4}[t],x_{2}[t])$

(64)

If the joint distribution had sufficient structure such that the conditional for each node had the same form, a piece of hardware could be built to sample from this PGM by building a 3x3 grid of sampling circuits that communicate only with their immediate neighbors.

### C.1 Quadratic EBMs

The primary constraint around building a hardware device that implements Gibbs sampling is that the conditional update given in Eq. (63) must be efficiently implementable. Generally, this means that one wants it to take a form that is "natural" to the hardware substrate being used to build the computer.

To satisfy this constraint, it is generally necessary to limit the types of joint distributions that a hardware device can sample from. An example of such a restricted family of distributions is quadratic EBMs.

Quadratic EBMs have energy functions that are quadratic in the model’s variables, which generally leads to conditional updates computed by biasing a simple sampling circuit (Bernoulli, categorical, Gaussian, etc.) with the output of a linear function of the neighbor states and the model parameters. These simple interactions are efficient to implement in various types of hardware. As such, Quadratic EBMs have been the focus of most work on hardware accelerators for Gibbs sampling to date.

In the main text, we discuss Boltzmann machines, which involve only binary random variables and are the most basic form of quadratic EBM. The Conditional Update for Boltzmann Machines requires biasing a Bernoulli random variable according to a sigmoid function of a linear combination of the model parameters and the binary neighbor states, as shown in the main text, Eq. 11. This conditional update is efficiently implementable using an RNG with a sigmoidal bias and resistors, as discussed in section K.

Here, we will touch on a few other types of quadratic EBM that are more general. Although the experiments in this paper focused on Boltzmann machines, they could be trivially extended to these more expressive classes of distributions.

#### C.1.1 Potts models

Potts models generalize the concept of Boltzmann machines to $k$-state variables. They have the energy function,

$E(x)=\sum_{i,j=1}^{N}\sum_{m,n=1}^{M}x_{m}^{i}J_{mn}^{ij}x_{n}^{j}+\sum_{i=1}^{N}\sum_{m=1}^{M}h_{m}^{i}x_{m}^{i}$

(65)

$J^{ii}_{mn}=0$

(66)

$x_{m}^{i}$ is a one-hot encoding of the state of variable $x^{i}$,

$x_{m}^{i}\in\{0,1\}$

(67)

$\sum_{m}x_{m}^{i}=1$

(68)

which implies that $x_{m}^{i}=1$ for a single value of $m$, and is zero otherwise. The distribution of any individual variable conditioned on it’s Markov blanket is,

$p(x_{m}^{i}=1|\text{mb}(x^{i}))=\frac{1}{Z}\exp{\left(-\beta\left(\sum_{j\in\text{mb}(x^{i}),n}J_{mn}^{ij}x_{n}^{j}+\sum_{j\in\text{mb}(x^{i}),n}x_{n}^{j}J_{nm}^{ji}+h_{m}^{i}\right)\right)}$

(69)

In the case that $J$ has the symmetry,

$J_{mn}^{ij}=J_{nm}^{ji}$

(70)

this reduces to,

$p(x_{m}^{i}=1|\text{mb}(x^{i}))\propto\frac{1}{Z}e^{-\theta_{m}^{i}}$

(71)

$\theta_{m}^{i}=\beta\left(2\sum_{j\in\text{mb}(x^{i}),n}J_{mn}^{ij}x_{n}^{j}+h_{m}^{i}\right)$

(72)

The parameters $\theta$ are defined to make it clear that this is a softmax distribution.

Therefore, to build a hardware device that samples from Potts models using Gibbs sampling, one would have to build a softmax sampling circuit parameterized by a linear function of the model weights and neighbor states. Potts model sampling is slightly more complicated than Boltzmann machine sampling, but it is likely possible.

#### C.1.2 Gaussian-Bernoulli EBMs

Gaussian-Bernoulli EBMs extend Boltzmann machines to continuous, binary mixtures. In general, this type of model can have continuous-continuous, binary-binary, and binary-continuous interactions. For simplicity, if we consider only binary-continuous interactions, the energy function may be written as,

$E(v,h)=\sum_{i=1}^{N_{v}}\frac{(v_{i}-b_{i})^{2}}{2\sigma_{i}^{2}}-\sum_{i=1}^{N_{v}}\sum_{j=1}^{N_{h}}\frac{v_{i}W_{ij}h_{j}}{\sigma_{i}^{2}}-\sum_{j=1}^{N_{h}}c_{j}h_{j},$

(73)

where $v_{i}\!\in\!\mathbb{R}$ are continuous variables with biases $b_{i}$ and variances $\sigma_{i}^{2}$, $h_{j}\!\in\!\{-1,1\}$ are binary variables with biases $c_{j}$, and $W_{ij}$ are interaction weights.

Due to the structure of the energy function, the update rule for the continuous variables corresponds to drawing a sample from a Gaussian distribution with a mean that is a linear function of the neighbor states,

$p\!\left(v_{i}\,\middle|\,\text{mb}(v_{i})\right)=\mathcal{N}\!\bigl(\mu_{i},\sigma_{i}^{2}/\beta\bigr),\qquad\mu_{i}=b_{i}+\sigma_{i}^{2}\sum_{j\in\text{mb}(v_{i})}W_{ij}h_{j}.$

(74)

The binary update rule is similar to the rule for Boltzmann machines,

$p\!\left(h_{j}=1\,\middle|\,\text{mb}(h_{j})\right)=\sigma\!\left(2\beta\,\left(\sum_{i\in\text{mb}(h_{j})}\dfrac{v_{i}W_{ij}}{\sigma_{i}^{2}}+c_{j}\right)\right)$

(75)

Hardware implementations of Gaussian-Bernoulli EBMs are more difficult than the strictly discrete models because the signals being passed during conditional sampling of the binary variables are continuous. To pass these continuous values, they must either be embedded into several discrete variables or an analog signaling system must be used. Both of these solutions would incur significant overhead compared to the purely discrete models.

## Appendix D A hardware architecture for denoising

The denoising models used in this work exclusively modeled distributions of binary variables. The reverse process energy function (Eq. 7 in the main text) was implemented using a Boltzmann machine. The forward process energy function $\mathcal{E}^{f}_{t-1}$ was implemented using a simple set of pairwise couplings between $x^{t}$ (blue nodes) and $x^{t-1}$ (green nodes). The marginal energy function $\mathcal{E}^{\theta}_{t-1}$ was implemented using a latent variable model (latent nodes are drawn in orange) with a sparse, local coupling structure.

### D.1 Implementation of the forward process energy function

Figure 9: Our hardware denoising architecture (a) An example of a possible connectivity pattern as specified in Table. 2. For clarity, the pattern is illustrated as applied to a single cell; however, in reality, the pattern is repeated for every cell in the grid. (b) A graph for hardware denoising. The grid is subdivided at random into visible (green) nodes, representing the variables $x^{t-1}$, and latent (orange) nodes, representing $z^{t-1}$. Each visible node $x^{t-1}_{j}$ is coupled to a (blue) node carrying the value from the previous step of denoising $x^{t}_{j}$ (note that these blue nodes stay fixed throughout the Gibbs sampling). 

From the exponential form of the discrete-variable forward process transition kernel given in Eq. (36), it is straightforward to derive a Boltzmann machine-style energy function that implements the forward process,

$\mathcal{E}^{f}_{t-1}=\sum_{i}\frac{\Gamma_{i}(t)}{2}x^{t}_{i}x^{t-1}_{i}$

(76)

where $x_{t}[i]\>\in\{-1,1\}$ indicates the $i^{th}$ element of the vector of random variables $x_{t}$ as usual.

### D.2 Implementation of the marginal energy function

We use a Boltzmann machine based on a grid graph to implement the marginal energy function. Our grids have both nearest-neighbor and long-range skip connections. A simple example of this is shown in Fig. 9 (a). This connectivity pattern is tiled such that every node in the bulk of the grid has the same connectivity to its neighbors. At the boundaries, connections that extend beyond the grid’s edges are not formed.

Within the grid, we randomly choose some subset of the nodes to represent the data variables $x_{t-1}$. The remaining nodes then implement the latent variable $z_{t-1}$. The grid is, therefore, a deep Boltzmann machine with a sparse connectivity structure and multiple hidden layers.

We use a particular set of connectivity patterns in the experiments in this article, which are specified in Table. 2. We say that node $(x,y)$ has a connection rule of the form $(a,b)$ if it is connected to nodes at positions $(x+a,y+b),(x-b,y+a),(x-a,y-b),(x+b,y-a)$, so each connection rule adds up to 4 edges from this node.

| Pattern | Connectivity |
| --- | --- |
| $G_{8}$ | $(0,1),\;(4,1)$ |
| $G_{12}$ | $(0,1),\;(4,1),\;(9,10)$ |
| $G_{16}$ | $(0,1),\;(4,1),\;(8,7),\;(14,9)$ |
| $G_{20}$ | $(0,1),\;(4,1),\;(3,6),\;(8,7),\;(14,9)$ |
| $G_{24}$ | $(0,1),\;(1,2),\;(4,1),\;(3,6),\;(8,7),\;(14,9)$ |

Table 2: Edges (ordered pairs) associated with graphs of various degrees.

As explicitly stated in Eq. 7 of the article, our variational approximation to the reverse process conditional has an energy function that is the sum of the forward process energy function and the marginal energy function. Physically, this corresponds to adding nodes to our grid that implement $x_{t}$, which are connected pairwise to the data nodes implementing $x_{t-1}$ via the coupling defined in Eq. (76). This connectivity is shown in Fig. 9 (b).

## Appendix E Energetic analysis of the hardware architecture

Our RNG design uses only transistors and can integrate tightly with other traditional circuit components on a chip to implement a large-scale sampling system. Since there are no exotic components involved that introduce unknown integration barriers, it is straightforward to build a simple physical model to predict how this device utilizes energy.

The performance of the device can be understood by analyzing the unit sampling cell that lives on each node of the PGM implemented by the hardware. The function of this cell is to implement the Boltzmann machine conditional update, as given in Eq. 11 in the main text.

There are many possible designs for the sampling cell. The design considered here utilizes a linear analog circuit to combine the neighboring states and model weights, producing a control voltage for an RNG. This RNG then produces a random bit that is biased by a sigmoidal function of the control voltage. This updated state is then broadcast back to the neighbors. The cell must also support initialization and readout (get/set state operations). A schematic of a unit cell is shown in Fig. 8.

We provide experimental measurements of our novel RNG circuitry in the main text, which establish that random bits can be produced at a rate of $\tau_{rng}^{-1}\approx\>10\>\text{MHz}$ using $\sim 350\text{aJ}$ of energy per bit. Fig. 15 (a) shows an output voltage waveform from the RNG circuit. It wanders randomly between high and low states. Critically, the bias of the RNG circuit (the probability of finding it in the high or low state) is a sigmoidal function of its control voltage, which allows for a straightforward implementation of the conditional update using linear circuitry.

Figure 10: A schematic of a possible Boltzmann machine sampling cell A linear resistor network computes a biasing voltage given the sign-corrected neighbor states $y_{n}=x_{n}\oplus s_{n}$. The output of this circuit biases an RNG that responds in a sigmoidal manner. This RNG processes freely when the clock is low and latches to a state when the clock is high. Upon the clock going high, the sampled state is broadcasted to the neighbors of the cell over wires.

The size of the RNG circuit can be used to anchor the dimensions of a future large-scale Gibbs sampling device. As shown in Fig. 15 (b), the RNG itself involves around 10 transistors and takes up $\sim\>3\mu m\times 3\mu m$ on the die. It is reasonable to imagine that the whole sampling cell could fit in $4\times$ this area and have a side length of $6\mu m$. Given this area, a $1000\times 1000$ grid of sampling cells would fit within a $6\text{mm}\times 6\text{mm}$ chip.

Building on the measured characteristics of our RNG, we will now develop simple physical models for the remaining components of the sampling system. These models can then be combined to estimate the energy consumption of the diffusion models developed in this article running on our hardware.

### E.1 Biasing circuit

The multiply-accumulation of the model weights and neighbor states can be performed using a resistor network, as shown in Fig. 10. The dynamics of this resistor network are described by the differential equation,

$\sum_{j=1}^{n+2}G_{j}\left(V_{dd}\>y_{j}-V_{b}\right)=C\frac{dV_{b}}{dt}$

(77)

where $y_{i}=x_{i}\oplus s_{i}$ is the XOR of the neighbor state $x_{i}$ with a sign bit $s_{i}$. There are $n$ variable neighbor states and two fixed inputs ($y_{n+1}=1$, $y_{n+2}=0$), which are important for implementing the fixed bias term in the conditional update. $V_{dd}$ is the supply voltage and $V_{b}$ is the output voltage that biases the RNG. $G_{i}$ represents the conductance of the resistor corresponding to the $i^{th}$ input. The capacitance $C$ represents the parasitic capacitance to ground associated with any real implementation of this circuit and is critical to forming realistic estimates of speed and energy consumption. Realistic values for an implementation of this circuit in our transistor process are shown in Fig. 11 (a).

Since this equation is first order, the dynamics exponentially relax to some fixed point $V_{b}^{\infty}$,

$V_{b}(t)=c\>e^{-t/\tau_{bias}}+V_{b}^{\infty}$

(78)

the time constant $\tau_{bias}$ is,

$\tau_{bias}=\frac{C}{G_{\Sigma}}$

(79)

and the fixed point is,

$V_{b}^{\infty}=\sum_{j=1}^{n+2}\frac{G_{j}}{G_{\Sigma}}V_{dd}y_{j}$

(80)

where the total conductance $G_{\Sigma}$ is,

$G_{\Sigma}=\sum_{j=1}^{n+2}G_{j}$

(81)

The RNG has a bias curve which takes the form,

$\mathbb{P}\left(x_{i}=1\right)=\sigma\left(\frac{V_{b}}{V_{s}}-\phi\right)$

(82)

inserting Eq. (80) and expanding the term inside the sigmoid,

$\frac{V_{b}}{V_{s}}-\phi=\sum_{j=1}^{n}\frac{G_{j}}{G_{\Sigma}}\frac{V_{dd}}{V_{s}}\left(x_{j}\oplus s_{j}\right)+\left[\frac{G_{n+1}}{G_{\Sigma}}\frac{V_{dd}}{V_{s}}-\phi\right]$

(83)

by comparison to the Boltzmann machine conditional, we can see that the first term implements the model weights (which can be positive or negative given an appropriate setting of the sign bit $s_{j}$), and the second term implements a bias.

The static power drawn by this circuit can be written in the form,

$P^{\infty}=\frac{C}{\tau_{bias}}V_{dd}^{2}(1-\gamma)\gamma$

(84)

where $0\leq\gamma\leq 1$ is the input-dependent constant,

$\gamma=\sum_{j=1}^{n+2}\frac{G_{j}}{G_{\Sigma}}y_{j}$

(85)

This fixed point must be held while the noise generator relaxes, which means that the energetic cost of the biasing circuit is approximately,

$\displaystyle\begin{split}E_{bias}\ap

...[457 lines truncated]