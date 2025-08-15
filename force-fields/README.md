Small description of force fields that can be found in `./ff-iteractions`

| ForceField                                      | Description                                                                        |
|-------------------------------------------------|------------------------------------------------------------------------------------|
| ff-core.offxml | This 2.2.1 force field pulled from Lexies 2.2.0 training with S data + Phoshate and Alkane data as a core-dataset|
| ff-aux.offxml  | This 2.2.1 force field pulled from Lexies 2.2.0 training with S data + Phoshate and Alkane data as an aux-dataset|  
| sage2.2.1-core-regularization10x.offxml | This 2.2.1 force field pulled from Lexies 2.2.0 training with S data + Phoshate and Alkane data as an aux-dataset, with 10x more flexible regularization in the priors|
| sage2.2.1-core-regularization100x.offxml | This 2.2.1 force field pulled from Lexies 2.2.0 training with S data + Phoshate and Alkane data as an aux-dataset, with 100x more flexible regularization in the priors|  
| sage2.2.1-alkanes-filtered.offxml  | sage2.2.1 valence trained on filtered set of linear alkanes |
| sage2.2.1-lipids-v1.0.offxml | sage2.2.1-alkanes-filtered.offxml VDW trained on heat of vaporization data of alkanes and alkenes up to tetradecane |
| sage2.2.1-lipids-v1.1.offxml   | Starting with sage2.2.1-lipids-v1.0 and training torsions on phosphate QC dataset |
| sage2.2.1-lipids-v1.2.offxml  |Starting with sage2.2.1-lipids-v1.0 then torsions trained on phosphate QC dataset, alkane QC dataset, Lipid v4.0 dataset |
| sage2.2.1-lipids-v1.0-revert.offxml| Starting with sage2.2.1-lipids-v1.0 then torsions trained on alkane data and entire sage2.2.0 data  |
|   |  |
|   |  |
| sage2.2.0-charmm36-phosphate.offxml| Swap sage 2.2.0 phospahtes with charmm36 parameters |                                            
| sage2.2.0_Lipid21NB.offxml | Swap sage 2.2.0 phospahtes with Amber Lipid21 nonbonded (LJ) parameters |          
| sage2.2.0-lipid21-phosphate.offxml   | Swap sage 2.2.0 phospahtes with Amber Lipid21 phosphate parameters | 
<!-- ENDOFTABLE -->
