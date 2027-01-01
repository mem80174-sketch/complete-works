Contents lists available at ScienceDirect

Applied Thermal Engineering journal homepage: www.elsevier.com/locate/ate

Research Paper

A comprehensive numerical study on heat transfer and frictioncharacteristics of offset-strip finsMattia Grespan a, ∗, Luigi Calò a,b, Lorenzo Carlesso a, Adriano Leonforte a, Diego Angeli c a DISMI - Dipartimento di Scienze e Metodi dell’Ingegneria, Università di Modena e Reggio Emilia, Via Amendola 2, Pad. Buccola, 42122, Reggio Emilia, Italyb VEMA Industries S.p.A., Via Guido Rossa 8, 43058, Sorbolo, Italyc Centro Interdipartimentale EN&TECH, Piazzale Europa 1, 42124, Reggio Emilia, Italy A R T I C L E I N F O

Keywords:Offset-strip finsStaggered finsHead lossesHeat transferDOEResponse surfacesCorrelationsCFD

A B S T R A C T

Offset-strip fins are among the most used geometries in compact heat exchangers. The geometric and flowparameters of the fins affect their heat transfer effectiveness and head losses. Hence, accurate predictive modelsare needed to guide the design process. However, most of the correlations available in the literature are validonly for a limited set of geometric configurations and flow regimes. This work discusses the derivation ofmultivariate response surfaces for the equivalent Darcy and Colburn factors in offset-strip fins. These surfacesfeature clear applicability ranges and extend over wide Reynolds and Prandtl number ranges (50≤Re≤12000,0.71≤Pr≤190). In addition, a novel empirical model for the Prandtl number scaling exponent is proposed. Theanalysis is carried out through a Design of Experiment approach, performed with computational techniques.Each numerical experiment is carried out by CFD analysis of a periodic fin geometry. The obtained responsesurfaces approximate CFD results with a mean deviation of ±8.4%. Moreover, application of the correlationsto the analysis of complete heat exchangers issued mean and maximum deviations of ±7.8% and ±20%,respectively, thus highlighting the usefulness of the proposed models for the accurate modelling of offset-stripfins in heat transfer applications.

1. Introduction  
1.1. Engineering and technical background  

In today’s industrial landscape, improving the efficiency of thermalprocesses and cycles is of paramount importance, due to rising energycosts and environmental concerns. Heat exchangers play a critical rolein most industrial thermal processes and improving their performancethrough advanced design techniques is of increasing technical interest [1]. In compact heat exchangers used for the thermal managementof specific systems, such as components of electric power trains inautomotive applications and power generation units, Offset-Strip Fins,commonly referred to by the acronym OSF, are among the most usedextended surfaces. OSFs, compared to conventional straight channels,feature augmented heat transfer effectiveness, which is mainly achievedby the periodic disruption and regrowth of boundary layers along thefin walls. Secondary contributions to the heat transfer enhancement aregiven by a slightly increased surface area, and by the periodic vortexshedding at the trailing edges of the fins, which favours fluid mixing.Of course, the improved heat transfer performance is accompanied byan increase in the head losses, which can be significant in certain ∗ Corresponding author.E-mail address: mattia.grespan@unimore.it (M. Grespan).

configurations. Therefore, it is essential to select the most appropriate geometric parameters in order to obtain acceptable compromisesbetween heat transfer effectiveness and pressure losses [2]. This is anintricate task, as the geometry of offset-strip fins is defined by a widenumber of parameters including, but not limited to, the fin pitch x,the fin height y, the offset length l, and the wall thickness t. Furthercomplications arise from the large variety of fluids that can be usedwith these fins. These include air and other gases which are typicalof the aerospace and power generation industries, as well as watermixtures and hydraulic or lubricating oils, which are more common inheavy-duty vehicle applications, such as agricultural and earth-movingequipment.Although over the years many studies have been carried out onstaggered fin arrays, the resulting predictive models can be considered valid and reliable only within narrow ranges of dimensionaland flow parameters. For this reason, the present analysis is aimedat the integration of the results obtained thus far through a DesignOf Experiment (DOE) procedure, carried out by means of computational techniques. The main goal of this work consists in obtaining aset of continuous response surfaces for the equivalent Darcy friction https://doi.org/10.1016/j.applthermaleng.2024.124083Received 29 February 2024; Received in revised form 12 July 2024; Accepted 31 July 2024

Available online 5 August 2024  
1359-4311/© 2024 The Author(s). Published by Elsevier Ltd. This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by  
nc-nd/4.0/).  

M. Grespan et al. Nomenclature

Latin letters Area [ m2] Coefficients in Eqs. (9) and (10) Vertical crush [m] p Specific heat [ J kg−1 K−1] Heat capacity rate [ W K−1] Coefficients in Eqs. (32) and (33) h Hydraulic diameter [m] Equivalent Darcy friction factor [–] Heat exchanger height [m] Colburn factor [–] Coefficients in Eqs. (11), (34), and (35) Offset length [m] Heat exchanger core length [m] Prandtl number scaling exponent [–] ch Number of internal channels [–]Nu Nusselt number [–]NTU Number of transfer units [–] Fluid pressure [Pa] Wetted perimeter [m]Pr Prandtl number [–] Heat flux [ W m−2]̇ Heat [ W] External corner radius [m]Re Reynolds number ∕ [–] Smoothing function Heat exchanger thickness [m]St Stanton number [–] Fin thickness [m] Temperature [K] ⃗ Fluid velocity [ m s−1] Overall heat transfer coefficient[ W m−2 K−1] Manifold width [m] Fin pitch [m] Fin height [m]Greek letters Concentrated loss coefficient [–] r Blockage ratio [–] Effectiveness [–] Thermal conductivity [ W m−1 K−1] Kinematic viscosity [ m2 s−1] Density [ kg m−3] Dimensionless temperature difference [–] Smooth step sharpness Generic independent variable factor f and the Colburn factor j, with suitable accuracy levels over acomprehensive part of the geometric and flow parameter space. Theseresponse surfaces, in the form of multivariate correlations, could alsobe employed for the geometric optimisation of heat exchangers for awide range of industrial applications. Furthermore, this work providesfor the first time a derivation of a Prandtl number scaling exponent,which is specific to offset-strip fins, and computed as a function of thegeometrical parameters. 1.2. Literature survey One of the most relevant texts regarding the design of heat exchangers is the one by Kays and London [3], in which the authors provided alarge experimental data set for large variety of fin geometries, includingoffset-strip fins. Analogous experimental data about actual fin cores can

Subscriptsb Bulkch Channelext Externalf FluidF Fanninghe Heat exchangeri Inletint Internall Laminaro Outletov Overlaprs Response surfaces Solidt Turbulentw WallSuperscripts* Dimensionless be found in [4]. The first predictive models for the thermohydraulicperformance of OSFs were introduced by Manson [5]. Other verywell-established correlations are those proposed by Wieting [6], whichconsist of piecewise defined power laws obtained from experimentaltests on 22 fin cores carried out in laminar and turbulent regimes.Wieting suggested extrapolating the laminar and turbulent curves todetermine the values of f and j in the transition region. Joshi andWebb [7] developed an analytical model for the determination ofheat transfer and friction performance of offset-strip fins in laminarflow, and a semi-empirical model for turbulent flow. Both modelsaccounted for the thickness of fin walls, and for microscopic geometricfeatures such as surface roughness and imperfections that arise fromthe manufacturing process. These models featured remarkable accuracylevels ( ±20%), however they also featured a complex formulation, sothe authors introduced more convenient power laws, analogous to theones proposed by Wieting [6], but with improved accuracy thanks to alarger database, and an empirical relation for the transition Reynoldsnumber as a function of the geometrical parameters. Joshi and Webbconducted their experiments with an aqueous ethylene glycol solutionas the working fluid, and considered additional data about air flowsavailable in the literature, thus the derived correlations can be considered reasonably valid over the range 0.71 ≤ Pr ≤ 7. Mochizuki et al. [8]tested several offset-strip and slotted fin cores, considering air as theworking fluid, and developed correlations in the form proposed byWieting [6]. A similar work is the one by Dubrovsky and Vasiliev [9].Manglik and Bergles [10] presented a revision of the data availablein the literature by attempting to unify the definitions of hydraulicdiameter and heat transfer area, as these are not given in some ofthe works or their formulation appears unclear. The authors focusedon the transition region and concluded that, for their configurations,the equivalent friction factor and the Colburn factor vary continuously with Re and that there is no noticeable discontinuity in thetransition region. Finally, the authors mentioned the problem of ahigh-frequency sound that can be emitted by some fin cores at certainflow regimes, but did not elaborate further. Similar high-intensity tonalnoise emissions were observed by Roesler et al. [11]. Dong et al. [12]obtained accurate correlations ( ±10% deviations) by introducing anadditional parameter to account for entrance effects in the fin cores.Kim et al. [13] investigated offset-strip fin performance by means ofcomputational methods. The authors tested several turbulence modelsbased on the eddy viscosity approach, including the standard − ,realisable − , and the − SST. The latter was found to be themost accurate with respect to the experimental results presented byManglik and Bergles [10]. In addition, the − SST turbulence model

showed promising accuracy levels when used to model oscillatory flowswith steady state simulations [14]. Kim et al. [13] also introduced anadditional geometric parameter called blockage ratio which indicatesthe portion of the fin frontal area occupied by the fin walls. The authorsalso investigated the effects of the Prandtl number on heat transferperformance, conducting CFD analyses with Pr-values ranging from0.72 to 50. Significant variations of the Colburn factor were found,suggesting that using the traditional Pr exponent (1/3) for the computation of the Colburn factor is not an adequate approximation. Yang andLi [15] studied entire offset-strip channels by means of steady-state CFDanalyses to account for entrance effects. The authors used the blockageratio like Kim et al. [13], but with a slightly different definition. Onthe basis of these correlations, Yang et al. [16] proposed an originalapproach based on relative entropy generation to determine optimalOSF geometric and flow parameters. In an effort to obtain improvedestimates of OSF performance, Yang et al. [17] introduced the actual finefficiency parameter to overcome the major limitations and simplifyingassumptions introduced by the classical fin efficiency definition [18].Peng et al. [19] proposed an innovative offset-strip fin architectureobtained by slightly bending an array of plain rectangular channels.Michna et al. [20] investigated the thermo-hydraulic performance ofOSFs at very high Reynolds number values 10000 ≤ Re h≤ 120000, associated with automotive and aerospace applications where maximumcompactness is sought at the expense of increased fan pumping power.Significant deviations were observed when these results were comparedwith those obtained by extrapolating the correlations of Manglik andBergles [10] and Muzychka and Yovanovich [21].Several authors investigated the effect of the Prandtl number ofthe working fluid on the heat transfer performance of offset-stripfins. Tinaut et al. [22] carried out experiments with lubricating oil,concluding that for such fluids the Prandtl number scaling exponentis closer to 0.4, as supposed to the traditionally used value of 1/3. Huand Herold [23,24] tested several working fluids with Prandtl numbervalues ranging from 3 to 150, and showed that the use of correlationsdeveloped on the basis of gas flows can lead to significant overestimations of the Colburn factor, possibly causing significant design errors.Guo et al. [25] developed correlations for heat transfer and pressurelosses for carbon steel OSFs operating with lubricating oil, concludingthat the thermohydraulic performance is mainly influenced by theaspect ratio and offset length [26]. In a following contribution [27] theauthors investigated the effects on heat transfer performance given bythe flow angle, which provided maximum improvement at 45 ◦. Xiang,Du, and Zhao [28] developed empirical correlations from numericalanalyses performed with Pr-values ranging from 2 to 13, consideringthe effects of fin offset, unlike most authors. Du et al. [29] employeda Genetic Algorithm to optimise the performance of an oil-to-air heatexchanger equipped with trapezoidal OSFs. Furthermore, the authorscompared the and values of the optimised solution with thosefrom the models by Wieting [6] and Manglik and Bergles [10], notingsignificant deviations attributed to the adoption of a trapezoidal crosssection and the high Pr-value of the considered working fluid. Recently,Kedam et al. [30] proposed an empirical predictive model based onan Artificial Neural Network (ANN), that was trained on a set of heattransfer and pressure loss data in air flows. This modelling approachallowed for the prediction of and values with deviations of 1%–2% with respect to the data points. Similarly, Chandan et al. [31]employed a stacking ensemble modelling approach and machine learning algorithms to derive a predictive model for the friction factor ofOSF-equipped micro channels, with a mean absolute error of 0.403%.Offset-strip fins are also widely used in multi-phase flows, such asrefrigerant cycles in electric vehicles heat pumps [32], as they offersignificant improvements in terms of heat transfer effectiveness compared to plain channels [33]. Several authors investigated evaporationand condensation phenomena in OSFs considering different refrigerantssuch as R133 [34], HFE-7100 [35], R134a [36], and others [37–40].

The careful analysis of the literature shows that in almost everywork, different definitions are adopted for the hydraulic diameter,the heat transfer area and the other geometric parameters, and it iseasy to fall into errors because the same symbols are used to describedifferent quantities. This makes the comparison between results difficult and sometimes impossible, as some authors do not specify howthey computed the reference velocity, the hydraulic diameter and theheat transfer area. Therefore, it is necessary to be cautious and payattention to what each research group identifies as reference quantities.Furthermore, it is clear that heat transfer performance is stronglyinfluenced by the working fluid, i.e. by its Prandtl number [41], but upto now a single and robust approach to address this problem has notbeen proposed yet. Finally, it is interesting to note how the proposedcorrelations become increasingly more complex as new parameters areadded through the years, suggesting that no definitive conclusions haveyet been drawn on the heat transfer and friction properties of offsetstrip fins, and that there is still ample room for new contributions tothe subject. 1.3. Modelling approach

The present research deals with the analysis of the single-phasethermohydraulic performance of offset-strip fins with straight verticalwalls, centred or symmetric offset, and filleted corners. The basicgeometric parameters such as fin pitch, fin height, and wall thicknessare defined as in the work by Yang and Li [15], but in this case different symbols are used to avoid any ambiguity. In addition, analyticalexpressions for hydraulic diameter and heat transfer area are providedto allow for their exact computation.A Design of Experiment analysis of heat transfer performance andpressure losses is carried out by means of computational techniques.The values of geometric and flow parameters are selected consideringthe most recurrent configurations in real industrial applications. Afull factorial DOE is performed with respect to the dimensionless finpitch, the offset length, and the flow regime, which is defined bypairs of Reynolds and Prandtl numbers. The resulting configurationsare studied by means of CFD analyses of basic fin modules obtainedby exploiting the periodicity of the geometry and of the flow along thestreamwise and spanwise directions. The solution to the incompressibleand periodic flow is attained by means of a validated conjugate heattransfer solver, based on a Finite Volume discretisation of the governing equations. Integral results on pressure losses and heat transfereffectiveness are presented by an equivalent Darcy friction factor andaverage Nusselt number, which are based on the fin height. Thesevalues are used to derive separate response surfaces for laminar andturbulent flow, which are then combined by means of a smoothinghyperbolic tangent function. The effect of the Prandtl number on heattransfer performance is manged by introducing the Colburn factor, andby computing the Pr scaling exponent as a function of the geometricparameters of the fins by performing dedicated CFD analyses. Thenumerical results and response surfaces are compared with some ofthe most relevant correlations available in the literature for a selectedgroup of geometric configurations.Finally, the response surfaces obtained in this work are validatedby computing the internal head losses and overall heat transfer ratesof three oil coolers, which feature offset-strip fins within the internalchannels. These results are compared with the available experimentaldata and numerical results obtained in a previous work, by performingdedicated CFD analyses for the examined fin geometry. 2. Problem statement This work is focused on offset-strip fins with straight verticalwalls and symmetric or centred offset. The front and top views ofthe examined offset-strip fin geometry are depicted in the drawingsof Fig. 1, along with the key dimensional parameters. The fin pitch,

Fig. 1. Front and top views of the examined offset-strip fin geometry, along with the most significant dimensions.

denoted by , is the distance between two consecutive vertical walls,including the thickness of one of the two walls . The external cornerradius between vertical and horizontal fin walls is denoted by , whilethe fin height is identified by . During the production process ofcompact heat exchangers the fins undergo mechanical deformationsas a result of the stacking of finned plates and brazing sheets. Themost marked effect consists of a vertical crushing, which is reproducedby cutting the outer fillet radii by an amount , so that they are nolonger tangent to the horizontal walls. is set to 0.5% of the fin heightto introduce a small deformation, that is not too excessive for theconfigurations with small pitch values. The centred offset constraintdetermines a relationship between fin pitch, the maximum value of theexternal fillet radius, and wall thickness: = 4 max − 2 . (1) The reference flow cross-sectional area and heat trasnfer surface aredepicted in the drawings of Fig. 2, while their analytical definitionsare reported in Appendix A.

3. Numerical methods  
3.1. Governing equations  

Offset-strip fins are modelled by means of basic unit geometries,which are obtained by exploiting the periodicity of the geometry andflow along the streamwise and spanwise directions. The flow is assumedincompressible, and periodic between the inlet and outlet sectionsof the examined periodic modules. The fluid velocity, pressure, andtemperature fields are obtained from the numerical solution of thesteady-state momentum, continuity, and energy equations, which indimensionless form read:

⎧⎪⎪⎪⎨⎪⎪⎪⎩

∗ ∗
∗ = −
∗
∗ + ∗[(

1  
Re  
+ ∗  
t)  

∗

∗] ∗ ∗ = 0 ∗ ∗ ∗ = ∗[( 1 Re Pr + ∗ t Pr t) ∗ ∗]

(2)

The temperature field within the fin walls is derived from the numericalsolution of the steady state heat equation. ∗( ∗ s ∗ ∗) = 0 (3)

The fin height is assumed as the reference length of the problem,while the velocity scale, defined as the integral mean velocity over theinlet surface, is taken as unitary. The Reynolds number is defined asfollows: Re = ̄ i . (4)

Fig. 2. Flow cross-sectional area (a) and heat transfer area (b) of the examinedoffset-strip fins.

The dimensionless thermal conductivity of the fin walls is derivedby scaling the thermal conductivity of aluminium by the one of theneighbouring fluid: ∗ s = Al f , (5)

the values of of aluminium and all the considered fluids are reportedin Table 1. At Re ≥ 1000, the - SST turbulence model [42], coupledwith a low-Reynolds wall modelling approach, is employed to computeeddy viscosity ∗ tin Eqs. (2), as it is the turbulence model that gives the

Fig. 3. Selected views of one of the generated computational grids, related to the geometrical configuration defined by ∗ = 0.7 and ∗ = 0.6. Table 1Reference values of thermal conductivity of aluminium and oil, water, and air flows.Aluminium Oil Water Air [W m−1 K−1] 237.0 0.129 0.609 0.024 best agreement between numerical and experimental results accordingto Kim et al. [13]. On the other hand, for all flows at Re ≤ 200

laminaranalyses are carried out, therefore, in this case eddy viscosity is setto zero. At Re = 500 laminar simulations are performed as long as asatisfactory degree of numerical convergence is achieved, i.e. when allresiduals are of the order of 10−6. Otherwise, the turbulence model isemployed. In the turbulent analyses, a unitary value for the turbulentPrandtl number Pr tis considered, on the basis of the Reynolds analogy. 3.2. Boundary conditions

Fully developed flow conditions are attained by enforcing suitablefield mapping boundary conditions for the velocity and temperaturefields, between the inlet and outlet sections. At each iteration of thesolution algorithm, the values of dimensionless velocity and temperature at each cell centre on the outlet patch are applied to the respectivecell centre on the inlet patch, after being scaled to maintain the desiredintegral mean values at the inlet: ̄ ∗ i = 1 and ∗ i = 0. At the outlet, thesurface mean pressure is set to a zero reference value ̄ ∗ o = 0, whileat the inlet a zero gradient condition is applied to pressure. Periodicconditions are enforced along the spanwise direction. At the top andbottom boundaries a uniform entering heat flux is imposed: ′′ ∗ = 1. Atthe walls, no-slip conditions are applied to the velocity field and a zeropressure gradient is imposed. Finally, continuity of temperature andheat flux is enforced at all fluid-solid interfaces. Table 2 summarisesthe boundary conditions described herein.

3.3. Spatial discretisation

A Finite Volume conjugate heat transfer solver, previously validatedin [43], and implemented in the open source software OpenFOAM7 [44], is employed for the numerical analyses. The previously discussed dimensionless framework is implemented by setting up thethermophysicalProperties file as shown in Appendix B. Spatial discretisation of convective terms is addressed with second-order upwindschemes, while diffusive terms are handled with central differencing schemes with explicit non-orthogonality correction. The momentum and continuity equations are decoupled by means of the SIMPLEmethod [45]. The computational domains are generated using an automated mesh generation script implemented in Glyph, the Tcl-basedscripting language for the commercial meshing tool Pointwise. Meshingstrategies and parameters are chosen with aim of obtaining grids withsatisfactory quality indicators, while maintaining a relatively simpleimplementation of the automated scripts and limiting the number ofcells of each computational mesh. On average, the resulting computational grids feature mean values of equiangle skewness of 0.045,mean mesh non-orthogonality of 5.75 degrees, and a number of cellsof roughly 2 millions. Fig. 3 shows one of the generated computationalgrids, where the fluid and solid regions are clearly highlighted. 3.4. Mesh sensitivity analysis

The dependence of numerical results on the computational gridis assessed by comparing local velocity and temperature results, andintegral results on head losses and heat transfer, which are representedby an equivalent Darcy friction factor and Nusselt number (for theirdefinitions refer to Section 5), obtained from three different gridsfeaturing the same topology. The analysis is conducted consideringan oil flow at Re = 50 and an air flow at Re = 12000, the latterrepresenting the worst case scenario in terms of the computation of

| | | | | | | |
| --- | --- | --- | --- | --- | --- | --- |
| Table 2Boundary conditions regions.Boundaries No-slipFluid | applied to the ∗ ⃗ ∗ Zero-gradient∗ | inlet, outlet, left and right Inlet Mapped Zero-gradient Mapped | boundaries, and top and Outlet Zero-gradient Fixed mean Zero-gradient | bottom surfaces in fluid and Left/right Periodic Periodic Periodic | solid Top/bottom No-slip Zero-gradient Fixed gradient | Fluid-solid interface Heat flux continuity |
| Solid | ∗ | Zero-gradient | Zero-gradient | Periodic | Fixed gradient | Heat flux continuity |

Fig. 4. Contours of dimensionless velocity magnitude and temperature difference obtained from the coarse, medium, and fine meshes at Re = 12000 and Pr = 0.71.Source: Colour schemes from [46]. wall normal gradients. Table 3 shows and Nu values, along withthe mean dimensionless wall distance, that are obtained from threecomputational meshes of an offset-strip fin with ∗ = 0.7 and ∗ = 0.6.The deviations in friction factor and Nusselt number related to eachgrid are computed by taking the value from the previous mesh as areference. In laminar flow, at Re = 50, the three meshes produce veryclose results, showing deviations well below 0.2% when comparingintegral results between the medium and fine grids. At Re = 12000 thesedeviations increase up to 7.2% for and 3.3% for Nu. Fig. 4 compareslocal results on dimensionless velocity magnitude and temperaturedifference (see Section 5) obtained from the three grids at Re =

Table 3Friction factor, Nusselt number, and mean dimensionless wall distance values obtainedfrom the coarse, medium, and fine computational meshes of a fin with ∗ = 0.7 and∗ = 0.6.Re Grid ∗ ̄ + Nu Nu Coarse 0.014 – 3.43 14.9 – –50 Base 0.007 – 3.44 15.0 0.4% 0.24%Fine 0.0035 – 3.44 15.0 −0.02% 0.16% Coarse 0.014 1.44 0.16 71.1 – –12 000 Base 0.007 0.64 0.14 67.1 −9.2% −5.6%Fine 0.0035 0.06 0.13 64.8 −7.2% −3.3%

12000,by means of contour plots on cross sections positioned at half of thefin height. The three velocity contours feature similar distributions,with the most noticeable differences found in the wakes between twosuccessive fin walls, thus affecting the prediction of pressure losses asseen in Table 3. On the other hand, in the temperature contours themost noticeable differences are spotted in the sub-channels generatedby the staggered fin profiles.Although the deviations observed between results from the mediumand fine grids are not insignificant, the meshing parameters associatedwith the medium grid are selected for the development of all computational grids for the following CFD analyses. This choice is aimed atachieving an acceptable tradeoff between accuracy and the required computational effort, which is particularly relevant in this case sincethe total number of CFD analyses amounts to 704 (see Section 4).On average, the medium sized grid requires roughly 27 core-hours forthe solution of a single flow rate, while the fine grid requires a muchhigher 865 core-hours, representing an increase in computational timewhich is arguably not justified by the accuracy improvements shown inTable 3. Furthermore, it should be stressed that the deviations observedat Re = 12000 really represent the most penalising scenario, while atlower Reynolds values much lower differences between integral resultsare expected, as confirmed by the numerical analyses carried out atRe = 50.

Fig. 5. Comparison between the dimensional (a) and flow (b) parameters consideredin this work with those analysed in previous works in the literature.

## 4. Design of experiment

The dependence of the thermohydraulic performance of OSFs ongeometric and flow parameters is evaluated by means of a Design ofExperiment procedure. The dimensionless fin pitch and offset length areassumed as the most influential geometric parameters [26], instead thefillet radius and wall thickness are considered of secondary importance.The levels of the dimensional parameters ∗, ∗ and of the flow parameters, i.e. pairs of Re and Pr values, are chosen considering a set ofconfigurations which are representative of real industrial applications,including coolers for hydraulic and lubricating oils, water radiators,and air to air heat exchangers [47]. Thus, eight levels are selectedfor ∗ and ∗, and eleven different flows are taken into account. Thefillet radius is varied indirectly by computing it as a function of finpitch and wall thickness, according to Eq. (1). This strategy allows forthe removal of one geometric parameter from the DOE, which vastlyreduces the number of numerical analyses to perform. On the otherhand, the effects of pitch and radius variations on thermohydraulicperformance may be confounded, as the fillet radius is aliased byEq. (1). In this case, this is deemed acceptable as the fillet radius is mostlikely to have a lower order influence on head losses and heat transferwith respect to the fin pitch [26]. The dimensionless wall thickness ∗

Table 4Selected levels for geometric and flow factors. ∗ 0.166 0.3 0.44 0.7 0.9 1.25 1.56 1.966∗ 0.3 0.6 1.6 2.5 3.5 5.0 8.0 18.75Re 50 100 200 500 1000 2000 3000 5000 12 000Pr 190 190 190 190 7 7 - 0.71 7 - 0.71 0.71 0.71 is kept constant at a value of 0.017, again in an effort to reduce thenumber of simulations, and because in real applications the choice ofthe wall thickness values is limited, due to the commercially availablealuminium sheets and the need to satisfy criteria of structural integrityand mechanical resistance of the heat exchangers.In an effort to obtain an accurate sampling of the parameter spacea full factorial DOE with respect to the factors ∗ and ∗ and the (Re,Pr) couples is performed. This is equivalent to performing a fractionalfactorial DOE with respect to ∗, ∗, ∗, Re, and Pr. Table 4 reports thelevels chosen for each geometric and flow factor, while the number ofnumerical analyses performed amounts to 704.The configurations studied in the present work are compared tothose analysed in some of the most relevant works available in theliterature in the plots of Fig. 5. The geometric configurations studied inthe literature are spread very unevenly over the geometric parameterspace, and some configurations are repeated among the different works.By examining the points distribution in Fig. 5(a) it is clear that thecorrelations proposed in the literature cannot be considered universal.Furthermore, given the irregularity of the distribution, it is also difficultto guess their actual field of applicability and to discern in which partsof the geometrical parameter space they represent an extrapolation.A clear advantage of the DOE approach presented in this work is theclear identification of the ranges of validity of the obtained responsesurfaces (Section 6), which are represented by the shaded areas ofthe plots of Fig. 5. Nevertheless, such an advantage comes at the costof a large computational effort. Moreover, an analysis of this scopewould be practically unfeasible if conducted by means of experimentaltechniques, which were used the most in the papers available in

theliterature.The graph of Fig. 5(b) clearly shows that most of the works availablein the literature deal with air flows ( Pr = 0.71) only, therefore theresulting correlations are to be considered reliable only for gas flows, asusually specified by the authors. The work presented by Kim et al. [13]is one of the few that considers higher Prandtl number fluids (up to50), in fact the associated correlations are those with the widest fieldof applicability.In closing, the present analysis should be seen as integrative withrespect to what has been done so far by other researchers, as the mainobjective is to cover the space of dimensional and flow parameters ina more uniform and systematic way, in order to obtain more generaland reliable response surfaces. Nevertheless, this work is by no meansdefinitive, given the large number and variability of the dimensionaland flow parameters associated with the application of offset-strip finsin compact heat exchangers.  
5. Numerical results  
Numerical flow field results are hereby presented by means ofdimensionless velocity and temperature contour plots, associated withcross sections positioned at the fins half height. The dimensionless temperature difference is computed according to its classic definition [18]:  
= w −  
w − b  
, (6)  
where w is the integral mean temperature over the heat transfer area ref , while bis computed as the mean of the mass flow weightedaverages of temperature on the inlet and outlet surfaces. Figs. 6 and7 depict an example of the aforementioned contour plots related to  

Fig. 6. Contour plots of dimensionless velocity magnitude on height centred cross sections, related to a laminar (left) and turbulent flow (right).Source: Colour scheme from [46].

Fig. 7. Contour plots of dimensionless temperature difference on height centred cross sections, related to a laminar (left) and turbulent flow (right). an offset-strip fin with ∗ = 0.7 and ∗ = 0.6. Furthermore, tworeference flows are considered: a laminar oil flow ( Re = 50, Pr =

190)and a turbulent air flow ( Re = 12000, Pr = 0.71). As expected, inlaminar regime the development of boundary layers along the fin wallsis much more evident with respect to the case of turbulent flow, andcoherently, greater velocity values are noted near the leading edgeof the fins. The presence of the fillet radii determines an asymmetrybetween the two flow passages formed at each interruption of theprofiles, resulting in slight asymmetries in the velocity and temperaturefields. It is interesting to note that even though in laminar regime thevelocity distribution features very mild asymmetries, the temperaturefield presents a really marked asymmetric distribution, suggesting thatthis behaviour is emphasised by large values of Prandtl number. In the turbulent regime, the wakes formed past each fin wall are much smalleralong the spanwise direction, than those generated in laminar flow.However, these wakes are never completely dissipated due to the shortoffset length. In this case, the flow asymmetries are more evident in thevelocity field than in the temperature one.Fig. 8 shows contour plots of Turbulent Kinetic Energy (TKE) on alongitudinal cross section and in the fluid volume near the fin walls,along with the distributions of local Nusselt number and friction coefficient. The 3D iso-surfaces of TKE in Fig. 8 are referred to TKE-valuesof 0.033, 0.035, and 0.046. The maximum values of TKE are noticednear the leading edge of the walls and in the wakes. Furthermore, it canbe observed that regions exhibiting high TKE values, indicative of highturbulent dissipation, correspond to areas where higher values of the

Fig. 8. Distributions of turbulent kinetic energy, local Nusselt number, and local friction coefficient, obtained at Re = 12000 and Pr = 0.71.

local friction coefficient can be observed on the fin walls. As expected,the largest values of local Nusselt number are observed near the leadingedge of the walls, while far lower values are noted on the side walls.The regions of high local Nu are broadly consistent with zones of largeturbulent kinetic energy.Integral head losses and heat transfer rates are evaluated by meansof an equivalent Darcy friction factor and mean Nusselt number. Theequivalent friction factor is derived from the Darcy-Weisbach formula, where the reference length is the fin height y: = (̄ i − ̄ o) ̄ 2 i , (7) overbars denote integral mean values over inlet (i) and outlet (o)sections. The mean Nusselt number over the heat transfer area is: Nu = ̇ ref ( w − b) , (8)

where ̇ stands for the heat entering the system through the top andbottom surfaces. Fig. 9 shows contour plots depicting the distributionsof and Nu over the examined configuration space, related to alaminar flow at Re = 50. As expected, the equivalent friction factordecreases with increasing fin pitch and offset length. Moreover, at smallpitch values and for large ∗-values the contour lines become almostvertical, underlining the reduced dependence of f on the offset lengthin this region of the parameter space. Conversely, this effect is not aspronounced for large pitch values, since the friction factor maintainsa more marked sensitivity with respect to the offset length. In laminarregime, the mean Nusselt number shows comparable trends to those ofthe friction factor, but in this case a much more pronounced dependence on the offset length is noted, especially towards the lower end ofthe considered fin pitch range. Fig. 10 shows analogous contour plots,related to turbulent a flow at Re = 12000. The friction factor distribution closely resembles its laminar flow counterpart, while the meanNusselt number features a local minimum for the values ∗ = 0.166 and ∗ = 1.6. This behaviour is investigated further by comparing thelocal Nusselt number distributions of three fins with a value of pitch of0.166 and ∗-values of 0.6, 1.6, and 2.5. The black rectangles in Fig. 11highlight the subtle differences between the obtained Nu distributionsin the central region of the upper surface of the fin profiles. The configuration with ∗ = 1.6 exhibits a notable absence of the high Nustrip that is clearly spotted in the other two configurations. Moreover,as emphasised by the magenta rectangles, the fins with ∗-values of 1.6and 2.5 feature regions of low Nusselt number in proximity to the filletradius on the lower portion of the side walls. The fin with ∗ = 0.6 features the largest of these regions and also lacks the region wherelarge values of Nusselt number are spotted in the configuration with∗ = 2.5. The observed differences between the three Nu distributionsare consistent with the Nusselt number minimum present in Fig. 10(b).Moreover, the latter appears to be related to the presence of the filletradius between the vertical and horizontal walls of the fins, since mostof the deviations between the distributions in Fig. 11 are observed incorrespondence of the radiused corners. 6. Derivation of response surfaces

The derivation of the response surfaces presents several challenges:first and foremost, the number of data points is quite large, and accurately representing them without the use of overly complex models is achallenging task. Furthermore, the selected levels for the geometric andflow factors are unevenly distributed, and they cover extremely wideranges spanning several orders of magnitude, especially in the case ofthe Reynolds and Prandtl numbers.An additional challenge arises from the laminar-turbulent transition,that occurs at different Reynolds numbers depending on the geometricparameters: in fins with the minimum pitch value ( ∗ = 0.166) thetransition Reynolds number is between 500 to 1000, while for all theother configurations it is located roughly between 250 to 500. Theoffset length has a comparatively minor influence on the transitionpoint with respect to the pitch, as it affects the transition of only afew fin configurations that feature a pitch of ∗ = 0.44. In the frameof the derivation of response surfaces and correlations, the laminarturbulent transition is usually addressed by deriving response surfacesfor each flow regime and prescribing the appropriate ranges of validity.Although this is a very straightforward and robust approach, it leadsto piecewise-defined response surfaces, which may not be suitable foroptimisation procedures as they are not continuous functions.The response surfaces presented in the following are obtained bydefining objective functions and fitting them to data points by means

Fig. 9. Contour plots of equivalent Darcy friction factor (a), and mean Nusselt number(b), obtained from the CFD analyses performed at Re = 50 and Pr = 190. In these plotsthe ∗ and ∗ axes are in logarithmic scale. However, the labels are in linear scale forbetter readability.

of a variant of the Levenberg–Marquardt algorithm [48], that is implemented in the SciPy library [49]. Although response surfaces obtaindedby least-squares regression may not be as accurate in approximating thebase data as those obtained by ANN-based approaches, they are usedin this analysis because of their advantages in terms of ease of implementation and application. All data points in the range 50 ≤ Re ≤ 200 are employed for the fit of the laminar functions while the ones inthe range 1000 ≤ Re ≤ 12000 are used for the turbulent fit. The datapoints obtained at Re = 500 are used to fit the laminar or turbulentresponse surfaces depending on the specific geometric configuration.The transition is managed by combining the response surfaces obtainedfor laminar and turbulent regimes by means of a smoothing function,based on the hyperbolic tangent, that is used to connect the twosurfaces around the suited transition point. 6.1. Equivalent darcy friction factor The dependence of the equivalent Darcy friction factor on theReynolds number is modelled by polynomial functions in log–log

Fig. 10. Contour plots of equivalent Darcy friction factor (a), and mean Nusselt number(b), obtained from the CFD analyses performed at Re = 12000 and Pr = 0.71. In theseplots the ∗ and ∗ axes are in logarithmic scale. However, the labels are in linearscale for better readability.

scale: log l = 1 log Re + 2 , (9) log t = 3 log−0.48 Re + 4. (10)

These formulations are used to correlate results on both pressure lossesand heat transfer (see Section 6.2) as they provide very good accuracylevels when used for extended surfaces [47]. The values of the coefficients found in Eqs. (9) and (10) are obtained from the followingrelation, as a function of the geometrical parameters: = 1( ∗) 2 + 3 ∗ + 4log ∗ + 5 ∗ + 6. (11)

Eq. (11) is formulated by progressively adding polynomial and logarithmic based terms as long as these provide significant improvements tothe accuracy of the response surface. The values of the coefficientsare determined through the aforementioned least-squares-based curvefitting procedure, and their values are listed in Table 5. In order tosuitably combine Eqs. (9) and (10) a smoothing function based on thehyperbolic tangent is formulated: = 1 2[ 1 + tanh (

− 0 )] . (12)

Fig. 11. Distributions of local Nusselt number related to offset-strip fins with pitch ∗ = 0.166 and values of offset length of 0.6 (left), 1.6 (middle), and 2.5 (right), obtained atRe = 12000 and Pr = 0.71.

In Eq. (12) stands for the generic independent variable, 0locates thesmooth step on the independent variable axis, while determines thesharpness of the transition. The laminar and turbulent response surfaces(Eqs. (9) and (10)) are combined into a single equation by employing a variant of Eq. (12) centred at the transition Reynolds numberRe trans: log = Re log t + (1 − Re) log l , (13)  
Re = 1 2[ 1 + tanh (  
log Re − log Re trans  
0.08 )] . (14)  
The transition Reynolds number is in turn determined by applyingthe previously defined smoothing function (Eq. (12)) between the Revalues of 750 and 350 which have been designated as transition values,on the basis of the fin dimensionless pitch alone. Re trans = ∗ 350 + (1 − ∗ ) 750 , (15)  
∗ = 1 2[ 1 + tanh (  
∗ − 0.166  
1.1 )] . (16)  

The values of transition Reynolds number in Eq. (15), along with thevalues of in Eqs. (14) and (16) were selected with the aim of maximising the accuracy of the overall response surface with respect to thedata points. The plots of Fig. 12 display CFD results for the equivalentDarcy friction factor, the obtained response surface (Eq. (13)), anda comparison with some of the most relevant correlations availablein the literature. The displayed configurations cover the limits of thegeometric parameter ranges and their median values. First of all, nearthe transition, a notable discontinuity between the laminar and theturbulent friction factor distributions is noted, as suggested by manyauthors [6–8], but in contrast with the results proposed by Manglikand Bergles [10], who argue that a smooth transition from laminarto turbulent of the friction factor should be observed. This is whatprompted the use of the previously discussed smoothing technique, thatappears adequate to correctly represent the transition for the examinedconfigurations, as the mean deviation between the response surface andthe data points is of 8.45%, as seen in Fig. 15(a).The numerical results and response surface obtained in this workare compared with some of the most relevant correlations available inthe literature including the ones from:

Table 5Values of coefficients in Eq. (11). 1 2 3 4 5 6 1 −345.50 1.00033743 345.5969 0.0651851 −0.00681313 −0.9987 2 4421.93 1.00032627 −4423.93 −0.367102 0.020911319 3.76899 3 −4091.5 0.00026439 0.820411 −0.282540 0.017530123 4095.36 4 1356.77 1.00001750 −1356.95 −0.049099 −0.00012869 −3.1953

• Joshi and Webb [7]laminar flow: Re h≤ Re ∗ h F = 8.12 Re−0.74 h ( h)  

−0.41

−0.02 (17) turbulent flow: Re h≥ Re ∗ h + 1000 F = 1.12 Re−0.36 h ( h)

−0.65 ( h)

0.17 (18)

• Manglik and Bergles [10] F = 9.6243 Re−0.7422 h −0.1856 0.3053 −0.2659 ×[ 1 + 7.669 ⋅ 10−8 Re 4.429 h 0.920 3.767 0.236

]

0.1 , (19)

• Mochizuki et al. [8]laminar flow: Re h < 2000 F = 5.55 ( h)

−0.32 −0.092 Re−0.67 h (20) turbulent flow: Re h≥ 2000 F = 0.83 ( h + 0.33)

−0.5

( h)

0.534 Re−0.20 h (21)

• Wieting [6]laminar flow: Re h≤ 1000 F = 7.661 ( h)

−0.384 −0.092 Re−0.712 h (22) turbulent flow: Re h≥ 2000 F = 1.136 ( h)

−0.781 ( h)

−0.534 Re−0.198 h (23)

Fig. 12. Equivalent Darcy friction factor: numerical results, developed response surface, and a comparison with the most relevant correlations from the literature for nine selectedgeometric configurations.

• Kim et al. [13]for r < 20% F = 7.91 −0.159 0.358 −0.033 Re 0.126 ln Re h−2.3 h (24) for 20% ≤ r < 25 F = 9.36 −0.0025 −0.0373 1.85 Re 0.142 ln Re h−0.623 h (25) for 25% ≤ r < 30% F = 5.58 −0.36 0.552 −0.521 Re 0.111 ln Re h−1.87 h (26) for 30% ≤ r ≤ 35% F = 4.84 −0.48 0.347 0.511 Re 0.0891 ln Re h−1.49 h (27) Eqs. from (17) to (27) are defined in terms of the dimensionlessparameters , r, , and which are: = − − , r =( 1 − 1 1 + + + 2) , = , = − .  

(28) The comparison with the correlations from the literature is carriedout by appropriately scaling the resulting values, to represent them in the frame of reference selected in this work. In particular, the Reynoldsnumber is multiplied by the ratio between the hydraulic diameter andfin height y, and by the ratio between the flow cross sections to correctfor the reference length and velocity. The resulting f values are thenscaled by the ∕ hratio to match the reference length selected in thiswork. From the results, it is clear that, although various correlationshave been developed over the years, none of them can be consideredas universal, as the observed deviations change substantially dependingon the geometric configuration. Although the correlations by Joshi andWebb [7] have a rather simple formulation, they show decent accuracylevels with respect to the numerical results, especially for small valuesof the fin pitch and offset length. On the other hand, other correlations featuring similar formulations such as those of Wieting [6] andMochizuki et al. [8] show far lower accuracy levels. The relations byManglik and Bergles [10] and Kim et al. [13] have much more complexformulations, but this does not always translate into improved accuracylevels, as these two correlations produce similar estimations that tendto be better aligned with CFD results at large ∗ and ∗ values. Asmentioned previously in Section 4, it is difficult to understand the casesin which the correlations from the literature represent extrapolationswith respect to their actual validity ranges, and this could explain thevery uneven accuracy levels observed in this comparison. 6.2. Colburn factor Compared to friction and pressure losses, heat transfer effectivenessdepends on one additional flow parameter, namely the Prandtl number.

M. Grespan et al. Traditionally, the dependence of the Nusselt number with respect to thePrandtl number is managed by introducing the Colburn factor: = Nu Re Pr = St Pr +1 , (29)

where n is the scaling exponent for the Prandtl number, which isusually set to 1/3 in most applications. Kays and London [3] discussedthe validity of this assumption by comparing results from analyticallaminar boundary layer solutions and turbulent flows in round tubes.The authors determined that the 1/3 power law is a reasonable approximation to scale heat transfer results related to gas flows with 0.5 ≤ Pr ≤

1.0. However, they also questioned the use of this approach outside ofgas flows and further suggested that the correct scaling exponent maydepend on the particular geometry of the problem.Following the suggestions from Kays and London, in this work thePrandtl scaling exponent is determined by performing four sets of CFDanalyses at the Re-values of 2000 and 3000 and Pr-values of 0.71 and7.0. The Prandtl exponent related to each geometric configuration isdetermined by the following equation:  
=  
log Nu  

|||

Pr=7− log Nu

|||

Pr=0.71 log 7 − log 0.71 . (30)

the results are then averaged over the two considered Re-values toderive the final n distribution. Fig. 13(a) shows the contour plot ofthe Prandtl number exponent obtained from CFD results scaled by itscanonical value 1/3. Most of the geometric configurations feature nvalues very different from 1/3: for fins with small pitch and offsetlength the scaling exponent is about half of its canonical value, whileit is twice that for configurations with large ∗-values. The classicalvalue of 1/3 appears as a good approximation only for a limited numberof configurations, which are identified by the white region in the plotof Fig. 13(a). Lastly, it is interesting to note that the sensitivity of thescaling exponent with respect to the offset length is pronounced onlyfor small pitch values, while it almost disappears as ∗ approaches itsmaximum value.The CFD derived n-values are also employed to derive a correlationas a function of the dimensional parameters: = (0.259 ( ∗)−1∕3 + 0.072) log ∗ + 0.044 log ∗ + 0.569 . (31)

Eq. (31) allows to obtain the value of the Prandtl exponent with a verygood approximation, as the average deviation with respect to the CFDresults is less than 4% (Fig. 13(b)). Eq. (31) is a good approximationfor 0.71 ≤ Pr ≤ 7 and 2000 ≤ Re ≤ 3000, while outside of theseranges this relation should be used with care if employed to scaleheat transfer results unrelated to this work, as lower accuracy levelscould be observed. In the present work these uncertainties are avoidedby consistently using these n-values to compute the values of Colburnfactor for all the considered flows, and purposely deriving correlationsfor the resulting j-values. This approach allows for the perfect alignment of heat transfer results in turbulent regime, i.e. for water and airflows, while noticeable discontinuities are expected between laminar(hydraulic oil) and turbulent results. Nevertheless, an accurate responsesurface for heat transfer performance can still be obtained by managingany jump or discontinuity by means of the smoothing function that wasemployed for the equivalent friction factor in Section 6.1. Of course,having an accurate description about the distribution of the Pr scalingexponent over the whole Reynolds and Prandtl numbers ranges wouldbe ideal, but this would require a much higher computational effort.The laminar and turbulent response surfaces for the Colburn factorare derived by means of the same procedure employed for the frictionfactor in Section 6.1: log l = 1 log0.2 Re + 2 (32) log t = 3 log2 Re + 4 (33)

Table 6Values of coefficients in Eqs. (34) and (35). 1 2 3 4 5 6 7 1 50.1014 −46.8119 1.06548 −0.0633 0.07918 1.06718 −8.5546 2 18.2244 −24.6789 0.76276 0.07360 −0.3988 −0.8820 10.3469 3 −11.656 0.000139 −6.7022 0.01874 0.29932 18.3093 – 4 1.4508 × 10−18 −21.3283 45.7714 0.03263 −3.6445 −47.141 –

The values of the coefficients found in Eqs. (32) and (33) are expressed as a function of the geometric parameters by the two followingrelations: 1, 2 = 1 ∗ + 2( ∗) 3 + 4 ∗ + 5log ∗ + 6log ∗log ∗ + 7 , (34) 3, 4 = 1( ∗) 2 + 3( ∗) 4 + 5log ∗ + 6; (35)

where the values of coefficients are again determined via the curvefitting procedure described in the introductory part of Section 6. Theresulting -values are reported in Table 6.The laminar and turbulent correlations are combined by means ofthe same smoothing function used for the equivalent Darcy frictionfactor (see Eq. (14)). The transition Reynolds number is again derivedby means of Eqs. (15) and (16), and the final response surface assumesthe familiar form: log = Re log t + (1 − Re) log l. (36)

The charts of Fig. 14 show numerical j factor results and a comparisonwith some of the most relevant correlations developed through theyears: • Joshi and Webb [7]laminar flow: Re h≤ Re ∗ h = 0.53 Re−0.5 h( h)

−0.15

−0.14 , (37) turbulent flow: Re h≥ Re ∗ h + 1000 = 0.21 Re−0.40 h ( h)

−0.24 ( h)

0.02 (38)

• Manglik and Bergles [10] = 0.6522 Re−0.5403 h −0.1541 0.1499 −0.0678 ×[ 1 + 5.269 ⋅ 10−5 Re 1.340 h 0.504 0.456 −1.055

]

0.1 , (39)

• Mochizuki et al. [8]laminar flow: Re h < 2000

= 1.37 ( h)

−0.25 −0.184 Re−0.67 h (40) turbulent flow: Re h≥ 2000 = 1.17 ( h + 3.75)

−1

( h)

0.089 Re−0.36 h (41)

• Wieting [6]laminar flow: Re h≤ 1000 = 0.483 ( h)

−0.162 −0.184 Re−0.536 h (42) turbulent flow: Re h≥ 2000

= 0.242 ( h)

−0.322 ( h)

0.089 Re−0.368 h (43)

• Kim et al. [13]

Fig. 13. Contour plot of the Prandtl scaling exponent obtained by CFD normalised by its canonical value of 1/3 (a) and deviations associated with the developed correlation (b).The ∗ and ∗in (a) are scaled logarithmically, but the labels report linearly scaled values for improved readability. for r < 20% = 1.96 −0.098 0.235 −0.154 Re 0.0634 ln Re h−0.623 h Pr 0.0348 (44) for 20% ≤ r < 25 = 1.06 −0.1 0.131 −0.08 Re 0.0323 ln Re h−0.856 h Pr 0.0532 (45) for 25% ≤ r < 30% = 1.3 0.004 0.251 −0.031 Re 0.0507 ln Re h−1.07 h Pr 0.051 (46) for 30% ≤ r ≤ 35% = 0.2 −0.125 0.21 −0.069 Re 0.0005 ln Re h−0.338 h Pr 0.0549 (47)

Also in this case, when possible, the results coming from the correlations have been suitably scaled to adapt them to the referencequantities selected in this work. The explicit calculation of the Prandtlnumber exponent allows for a perfect alignment of the Colburn factorsin turbulent regime, while considerable jumps occur near the laminarturbulent transition. It is very interesting to note that with decreasing offset length and pitch, the discontinuity between laminar and turbulent results tends to be less pronounced until it almost disappears forthe configuration with ∗ = 0.166 and ∗ = 0.3. Although the Prandtlnumber exponent was computed from results associated with Pr-valuesof 0.71 and 7, it represent an excellent approximation for scaling resultsreferred to the much higher value of Prandtl number of 190, providedthat they refer to a turbulent flow. This can be noted by examiningthe Colburn factor values obtained at Re = 500 and Pr = 190, whichare perfectly aligned with water and air results. These results suggeststhat, in offset-strip fins, the Prandtl number exponent is most influencedby the flow regime and that this behaviour is very sensitive to thegeometric configuration. On the other hand, if n is computed fromreliable results, it can be considered valid over a large Prandtl numberrange, that effectively covers all the fluids of interest when dealing withcompact heat exchangers.In general, the correlations from the literature represent an acceptable approximation for the numerical results obtained in turbulentflow conditions and for small pitch and offset length values, whilethe deviations tend to increase with growing ∗ and ∗. In laminar

Fig. 14. Colburn factor: numerical results, developed response surface, and a comparison with the most relevant correlations from the literature for nine selected geometricconfigurations.

regime most of the correlations from the literature tend to greatly overestimate the Colburn factor for most of the geometric configurations.Nevertheless, it should be emphasised that most of these correlationswere derived from experimental tests and CFD simulations related toair flows, and they were obtained by using the canonical value of 1/3for the Prandtl scaling exponent, therefore large deviations should beexpected [23,24].The Colburn factor response surface developed in this work is ingood agreement with the numerical results, as shown by the plot ofFig. 15(b). The mean deviation between the numerical results and theresponse surface is 8.3%. 6.3. Validation

The obtained response surfaces are validated by computing theinternal head losses and overall heat transfer rates of three heat exchangers equipped with offset-strip fins, and comparing the results withthe available experimental data. The examined units are oil coolersintended for lubricating or hydraulic oils, their external geometry isdepicted in the drawing of Fig. 16(a), along with their most relevantdimensions: the height H, the main channel length L, the width ofthe two manifolds W, and the thickness S. The dimensional valuesof the coolers are reported in Table 7, along with an identificationacronym for future reference. A picture depicting one of the actual heatexchangers is shown in Fig. 16. The internal channels of the three oil

Table 7External dimensions of the Geometrical parameters of the three examined oil coolers.ID [mm] [mm] [mm] [mm] ch O80 80 304 60 500 20O94 94 309 60 500 21O113 113 305 60 500 20 coolers feature the same exact offset-strip fin geometry, with a heightof = 3 mm, a pitch of = 1.5 mm, an offset length of = 5 mm, and awall thickness of = 0.2 mm. The front and top views of the internal finare depicted in the drawing of Fig. 17(a), together with the previouslylisted dimensions. In the external channels of each cooler, wavy finsare employed to enhance heat transfer. They feature a triangular crosssection and their geometry is shown in the drawing of Fig. 17(b), alongwith the main dimensions.The internal losses and overall heat transfer rates associated to thethree oil coolers are evaluated by following the approach presentedin [47], and by substituting the correlations for the offset-strip finin Fig. 17(a) that were derived in [47] with the response surfacesdeveloped in the present work. The internal losses are computed as thesum of the losses of the internal channels, which are modelled as adistributed loss via the Darcy-Weisbach formula, and the two concentrated losses modelling the effects of the inlet and outlet manifolds. The

Fig. 15. Deviations between numerical results and estimations from the derived response surfaces for the equivalent Darcy friction factor (a) and Colburn factor (b).

Fig. 16. Schematic of the external geometry and relevant dimensions of the three examined oil coolers (a) and an actual picture of one of the tested coolers (b).

Fig. 17. Drawings depicting the front and top views of the offset-strip (a) and wavy (b) extended surfaces employed in the internal and external channels, respectively. overall internal losses are given by: = 1 2(i 2 i, the owner + 2 ch + o 2 o, the owner), (48)

where i and o are the concentrated loss coefficients related to theinlet and outled manifolds, respectively. These are derived from theresults of CFD analyses performed on these exact heat exchangers [47].As previously mentioned, the friction factor in Eq. (48) is obtained fromthe response surface derived in Section 6.1, i.e. Eq. (13).The heat transferred between the two fluids is assessed by the−NTU method assuming uniform heat transfer coefficients. The globalheat transfer coefficient and surface area product is obtained from theseries of the internal and external thermal resistances: = 1 int + ext = 1 1 int int + 1 ext ext . (49)

The internal heat transfer coefficient int is computed by means of theColburn factor response surface derived in this work (Eq. (36)). Onthe other hand, the external one is computed from the CFD derivedcorrelations proposed in [47]. Finally, the effectiveness of the three oilcoolers is computed under the hypothesis of unmixed fluids in a crossflow arrangement: = 1 − exp [ max min NTU0.22 { exp [ − min max NTU0.78] − 1}] . (50)

The three oil coolers were also the subject of experimental tests thatwere carried out at the wind tunnel of Virtual Vehicle Research GmbH,during which the values of the internal head losses and the overallheat transfer rates were measured for several values of the internal andexternal flow rates. Please refer to [47] for further details.Fig. 18 shows the comparison between the numerical results obtained in the present work, the corresponding results from [47] andthe experimental data, regarding internal head losses and heat transferrates. In these plots the values of pressure drop and heat transfer rateare scaled by their respective maximum experimental value. Numericaland experimental results are in very good agreement, as in both plotsalmost all the tested points feature deviations lower than 20%. Onaverage, the deviation between the numerical and experimental valuesof the heat transfer rate is 8.8%, which is a slight improvement overthe numerical results from [47], that feature a mean deviation of 9.9%with respect to the experimental data. The mean deviation betweenthe numerical and experimental results on internal head losses is of6.8%. These results are particularly noteworthy, since the response surfaces developed in this work were obtained considering only nominalgeometric data and close to ideal fin geometries. On the other hand,finned surfaces in actual heat exchangers may feature severe shapedeformations and residual metal scraps resulting from the manufacturing process, which, aside from experimental uncertainties, may be the major cause of deviations between numerical and experimental results.The response surfaces developed in this work allow for obtainingnumerical results that, on average, are as accurate as the ones obtainedfrom dedicated CFD analyses, thus corroborating the validity of theanalysis presented in this work. 7. Concluding remarks

In this work, a comprehensive study on the heat transfer and frictionproperties of offset-strip fins with vertical walls, radiused corners, andcentred offset was presented. The dependence of the equivalent Darcyfriction factor and Colburn factor on geometric and flow parameterswas evaluated through a DOE procedure, where each configuration wasstudied by CFD analysis of a periodic fin module. Numerical resultswere used to derive response surfaces for and with well definedapplicability ranges, improving on the correlations available in theliterature, which are developed on configuration sets that are highly unevenly distributed over the design space. The derived response surfacesshowed mean accuracy values of ±8.4% with respect to the CFD results,and mean and maximum deviations of ±7.8% and ±20%, when validatedagainst experimental data on complete heat exchangers. Novel resultson the effect of the Prandtl number on heat transfer performancewere also provided through the direct calculation of the Pr scalingexponent, , from numerical results. These results showed that, at leastin the case of offset-strip fins, the common assumption of =

1∕3,typical of the Chilton-Colburn analogy and used in the vast majority ofstudies, can be regarded as valid and accurate only for a small subset ofgeometric configurations, and that varies significantly as a functionof the geometric parameters. Hence, for this specific case, an originalcorrelation for the Prandtl scaling exponent was proposed here. In conclusion, the novel data and correlations proposed in the present workare expected to have a positive impact on the design and performanceassessment of heat exchangers with offset-strip fins. Furthermore, thepredictive model proposed for the Prandtl scaling exponent representsa promising approach to accurately and systematically model Prandtlnumber effects on heat transfer effectiveness. Declaration of competing interest

The authors declare the following financial interests/personal relationships which may be considered as potential competing interests:Diego Angeli reports a relationship with VEMA Industries S.p.A thatincludes: funding grants. Luigi Calò reports a relationship with VEMAIndustries S.p.A that includes: employment. If there are other authors,they declare that they have no known competing financial interests orpersonal relationships that could have appeared to influence the workreported in this paper.

M. Grespan et al.  
Data availability  
The data that has been used is confidential.  
Appendix A  
The flow cross-sectional area of the considered OSF geometryequates to: f = 2 − w , (A.1)  
where w stands for the portion of frontal area occupied by the finwalls: w = 2 2  
[ arcsin − 2 − arcsin (  

− )] + 2 [√ 2 − 2 − ( − )√ 2 − 1] + 2 ( − + 2 2 + ) .

(A.2)

The wetted perimeter is given by: = 4{ + + [ − 2 − arcsin (√ 2 − 2)]} − 2 − 4 √ 2 − 2 . (A.3)

The heat transfer area ref consists of the whole fluid-solid interfaceof the fins, including leading and trailing edges, along with the areawetted by the fluid on the upper and lower horizontal surfaces: ref = 2 + 4 ( w − 2 ov) , (A.4) where ov is the portion of fin walls frontal area given by the overlapof two successive single fins. ov = 2 [ arcsin (

+ −

) − arcsin (

− )]+ ( + − )√ ( + )(2 − − ) + ( − )√ 2 − 2 (A.5)

Fig. 18. Comparison between the numerically obtained values of internal head losses (a) and heat transfer rates (b) with the numerical results from [47] and the availableexperimental data.

## Appendix B

/*--------------------------------*- C++ -*----------------------------------*\  
| ========= | |  
| \\ / F ield | OpenFOAM: The Open Source CFD Toolbox |  
| \\ / O peration | Version: 7.0 |  
| \\ / A nd | Web: www.OpenFOAM.org |  
| \\/ M anipulation | |  
\*---------------------------------------------------------------------------*/  
FoamFile  
{  

| version | 2.0; |
| --- | --- |
| format | ascii; |
| class | dictionary; |
| location | "constant/fluid-cells"; |
| object | thermophysicalProperties; |

}  
// * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * //  
#include "../../initialConditions"  
thermoType  
{  
type heRhoThermo;  
mixture pureMixture;  
transport const;  
thermo hConst;  
equationOfState rhoConst;  
specie specie;  
energy sensibleEnthalpy;  
}  
mixture  
{  

specie {

nMoles 1; // placeholder molWeight 1; // placeholder

}  
thermodynamics  
{  
Cp #calc "$Re*$Pr";  
Hf 0;  
}  
transport  
{  
mu #calc "1.0/$Re";  
Pr $Pr;  
}  
equationOfState  
{  

rho 1;

}

} // ************************************************************************* //

M. Grespan et al.  
References  
[1] O.O. Fadodun, O.G. Fadodun, A. Kaood, Hydrothermal performance and entropyproduction rate of rgo-co3o4/h2o hybrid nanofluid in corrugated-convergingpipes, Int. J. Therm. Sci. 199 (2024) 108911.[2] M.A. Hassan, A. Kaood, Multi-criteria assessment of enhanced radiant ceilingpanels using internal longitudinal fins, Build. Environ. 224 (2022) 109554.[3] W.M. Kays, A.L. London, Compact Heat Exchangers, third ed.,  
McGraw-Hill,1984.[4] A.L. London, R.K. Shah, Offset rectangular plate-fin surfaces—Heat transfer andflow friction characteristics, J. Eng. Power 90 (3) (1968) 218–228.[5] S.V. Manson, Correlations of Heat-Transfer Data and of Friction Data forInterrupted Plane Fins Staggered in Successive Rows, Technical Report,  

NASA,1950.[6] A.R. Wieting, Empirical correlations for heat transfer and flow friction characteristics of rectangular offset-fin plate-fin heat exchangers, ASME J. Heat MassTransf. 97 (3) (1975) 488–490.[7] H.M. Joshi, R.L. Webb, Heat transfer and friction in the offset stripfin heatexchanger, Int. J. Heat Mass Transfer 30 (1) (1987) 69–84.[8] W.J. Yang S. Mochizuki, Y. Yagi, Transport phenomena in stacks of interruptedparallel-plate surfaces, Exp. Heat Transfer 1 (2) (1987) 127–140.[9] E.V. Dubrovsky, V.Y. Vasiliev, Enhancement of convective heat transfer inrectangular ducts of interrupted surfaces, Int. J. Heat Mass Transfer 31 (4)

(1988)807–818.[10] R.M. Manglik, A.E. Bergles, Heat transfer and pressure drop correlations for therectangular offset strip fin compact heat exchanger, Exp. Therm Fluid Sci. 10(2) (1995) 171–180, Aerospace Heat Exchanger Technology.[11] S. Roesler, B. Kerler, J. Kuehndel, S. Forker, Experimental and numericalinvestigation of flow instabilities in offset strip fin heat exchanger geometries, in:International Heat Transfer Conference Digital Library, Begel House Inc., 2023.[12] J. Dong, J. Chen, Z. Chen, Y. Zhou, Air-side thermal hydraulic performance ofoffset strip fin aluminum heat exchangers, Appl. Therm. Eng. 27 (2007) 306–313.[13] M.S. Kim, J. Lee, S.J. Yook, K.S. Lee, Correlations and optimization of aheat exchanger with offset-strip fins, Int. J. Heat Mass Transfer 54 (9) (2011)2073–2079.[14] M.S. Kim, K.S. Lee, The thermoflow characteristics of an oscillatory flow inoffset-strip fins, Numer. Heat Transfer A 58 (11) (2010) 835–851.[15] Y. Yang, Y. Li, General prediction of the thermal hydraulic performance for platefin heat exchanger with offset strip fins, Int. J. Heat Mass Transfer 78 (2014)860–870.[16] Y. Yang, Y. Li, B. Si, J. Zheng, Performance evaluation of heat transferenhancement in plate-fin heat exchangers with offset strip fins, Physics Procedia67 (2015) 543–550, Proceedings of the 25th International Cryogenic EngineeringConference and International Cryogenic Materials Conference 2014.[17] Y. Yang, Y. Li, B. Si, J. Zheng, R. Kang, Analysis of the fin performance of offsetstrip fins used in plate-fin heat exchangers, J. Heat Transfer 138 (10)

(2016)101801.[18] F.P. Incropera, D.P. DeWitt, T.L. Bergman, A.S. Lavine, et al., Fundamentals ofHeat and Mass Transfer, Vol. 6, Wiley, New York, 1996.[19] H. Peng, X. Ling, J. Li, Performance investigation of an innovative offset strip finarrays in compact heat exchangers, Energy Convers. Manage. 80 (2014) 287–297.[20] G.J. Michna, A.M. Jacobi, R.L. Burton, An experimental study of the frictionfactor and mass transfer performance of an offset-strip fin array at very highreynolds numbers, J. Heat Transfer (2007).[21] Y.S. Muzychka, M.M. Yovanovich, Modeling the f and j characteristics fortransverse flow through an offset strip fin at low reynolds number, J. Enhanc.Heat Transfer 8 (4) (2001) 243–259.[22] F.V. Tinaut, A. Melgar, A.A.R. Ali, Correlations for heat transfer and flow frictioncharacteristics of compact plate-type heat exchangers, Int. J. Heat Mass Transfer35 (7) (1992) 1659–1665.[23] K.E. Herold, S. Hu, Prandtl number effect on offset fin heat exchanger performance: predictive model for heat transfer and pressure drop, Int. J. Heat MassTransfer 38 (1995) 1043–1051.[24] S. Hu, K.E. Herold, Prandtl number effect on offset fin heat exchanger performance: experimental results, Int. J. Heat Mass Transfer 38 (6) (1995)1053–1061.[25] L. Guo, J. Chen, F. Qin, Z. Chen, W. Zhang, Empirical correlations for lubricantside heat transfer and friction characteristics of the hpd type steel offset stripfins, Int. Commun. Heat Mass Transfer 35 (2008) 251–262.

[26] L. Guo, F. Qin, J. Chen, Z. Chen, Y. Zhou, Influence of geometrical factors andpressing mould wear on thermal-hydraulic characteristics for steel offset stripfins at low reynolds number, Int. J. Therm. Sci. 46 (12) (2007) 1285–1296.[27] L. Guo, F. Qin, J. Chen, Z. Chen, Lubricant side thermal–hydraulic characteristicsof steel offset strip fins with different flow angles, Appl. Therm. Eng. 28 (2008)907–914.[28] H. Xiang, W. Du, J. Zhao, Numerical investigation on the thermal-hydraulicperformance of high prandtl number fluid in offset strip fin with different offset,Int. J. Heat Mass Transfer 220 (2024) 124915.[29] J. Du, M.N. Yang, S.F. Yang, Correlations and optimization of a heat exchangerwith offset fins by genetic algorithm combining orthogonal design, Appl. Therm.Eng. 107 (2016) 1091–1103.[30] N. Kedam, D.A. Uglanov, E.V. Blagin, A.A. Gorshkalev, R.A. Panshin, J. Liu,Unified ann model for heat transfer factor (j) and friction factor (f) predictionin offset strip and wavy fin pfhes, Case Stud. Therm. Eng. 53 (2024) 103845.[31] K. Chandan, K.V. Nagaraja, F. Gamaoun, T.V. Smitha, N. Neelima, Umair Khan,A.M. Hassan, Improving flow efficiency in micro and mini-channels with offsetstrip fins: A stacking ensemble technique for accurate friction factor prediction insteady periodically developed flow, Case Stud. Therm. Eng. 56 (2024) 104232.[32] M. Salman, P. Dhamodharan, R. Prabakaran, S.C. Kim, Condensation heattransfer performance of r290 in a plate heat exchanger for electric vehicle heatpumps, Int. J. Therm. Sci. 203 (2024) 109103.[33] J. Kim, Y. Park, H. Choi, J. Oh, H. Lee, Analyses of the thermal and hydrauliccharacteristics of a perpendicular-flow offset-strip-fin heat exchanger for electricvehicles, Int. J. Heat Mass Transfer 226 (2024) 125520.[34] B. Kim, B. Sohn, An experimental study of flow boiling in a rectangular channelwith offset strip fins, Int. J. Heat Fluid Flow 27 (3) (2006) 514–521.[35] B. Pulvirenti, A. Matalone, U. Barucca, Boiling heat transfer in narrow channelswith offset strip fins: Application to electronic chipsets cooling, Appl. Therm.Eng. 30 (14) (2010) 2138–2145.[36] C. Ranganayakulu, S. Kabelac, Boiling of r134a in a plate-fin heat exchangerhaving offset fins, J. Heat Transfer 137 (12) (2015) 121002.[37] R. Prabakaran, M. Salman, P.G. Kumar, D. Lee, S.C. Kim, Heat transfer andpressure drop characteristics of r1234yf during evaporation in a plate heatexchanger with offset strip fins: An experimental study, Int. J. Heat Mass Transfer194 (2022) 123091.[38] R. Prabakaran, M. Salman, D. Lee, S.C. Kim, Condensation of r1234yf in a plateheat exchanger with an offset strip fin flow structure for electric vehicle heatpumps, Int. Commun. Heat Mass Transfer 143 (2023) 106699.[39] M. Salman, P. Dhamodharan, R. Prabakaran, S.C. Kim, Condensation heattransfer characteristics of low gwp r290/r1270 blend in a plate heat exchangerfor ev heat pumps, in: Korean Society of Automotive Engineers Fall Conferenceand Exhibition, 2023, p. 1818.[40] P. Dhamodharan, M. Salman, R. Prabakaran, S.C. Kim, Comparative analysis ofr290 and r1234yf cooling performance in offset strip-fin plate heat exchanger forelectric-vehicle battery thermal management, Int. Commun. Heat Mass Transfer157 (2024) 107708.[41] X. Zheng, Z. Qi, A comprehensive review of offset strip fin and its applications,Appl. Therm. Eng. 139 (2018) 61–75.[42] F.R. Menter, Two-equation eddy-viscosity turbulence models for engineeringapplications, AIAA J. 32 (8) (1994) 1598–1605, Cited by: 13968; All OpenAccess, Green Open Access.[43] M.R. Pendar, J.C. Páscoa, R. Lima, Numerical investigation of automotive paintoven for improving the thermal efficiency, in: Fluids Engineering DivisionSummer Meeting, Vol. 85840, American Society of Mechanical Engineers,

2022,V002T05A032.[44] H.G. Weller, G. Tabor, H. Jasak, C. Fureby, A tensorial approach to computational continuum mechanics using object-oriented techniques, Comput. Phys. 12(6) (1998) 620–631.[45] S.V. Patankar, D.B. Spalding, Paper 5 - a calculation procedure for heat, massand momentum transfer in three-dimensional parabolic flows, in: S.V. Patankar,A. Pollard, A.K. Singhal, S.P. Vanka (Eds.), Numerical Prediction of Flow, HeatTransfer, Turbulence and Combustion, Pergamon, 1983, pp. 54–73.[46] F. Crameri, Scientific colour maps, 2023.[47] M. Grespan, A. Leonforte, M. Cavazzuti, L. Calò, D. Angeli, Accurate reducedorder modelling of plate-fin heat exchangers, in: International Heat TransferConference Digital Library, Begel House Inc., 2023.[48] D.W. Marquardt, An algorithm for least-squares estimation of nonlinearparameters, J. Soc. Ind. Appl. Math. 11 (2) (1963) 431–441.[49] P. Virtanen, et al., SciPy 1.0: Fundamental algorithms for scientific computingin python, Nat. Methods 17 (2020) 261–272.

