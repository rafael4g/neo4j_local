import duckdb 
import pandas as pd
import warnings

warnings.filterwarnings('ignore')
pd.set_option('display.max_columns',None)
pd.set_option('display.max_colwidth', None) 
pd.set_option('display.max_rows',None)

def df_map() -> pd.DataFrame:

    con = duckdb.connect('C:/Dados/neo4j/src/duck_db/db_local.duckdb')
    path_files = 'C:/Dados/dbt/bucket/_folha/*.parquet'
    q=f"""
    with
        v__selected as (
            select 
                *
                , (
                    year(
                        strptime(DT_INI_VIGENCIA::VARCHAR, '%Y-%m-%d %H:%M:%S')
                    ) * 100 + month(
                        strptime(DT_INI_VIGENCIA::VARCHAR, '%Y-%m-%d %H:%M:%S')
                    )
                ) as DT_VIGENCIA 
            from '{path_files}'
        )
            
        select 
            NM_COLABORADOR as name
            , NM_CARGO as position
            , replace( trim(string_split(NM_CARGO, ' ')[1]) ,'.','') AS position_flag
            , NM_NIVEL_ESCOLARIDADE as education
            , GESTOR as works_for
            , GERENCIA_AREA as manager
        from v__selected
        where 1=1
        and DT_VIGENCIA = 202510
        and LEFT(trim(NM_REGIONAL),3) = 'RSI'
        and TRIM(NM_CIDADE) = 'CAMPINAS'
    """
    df = con.execute(q).fetch_df()
    df_records = df.to_dict("records")

    con.execute('vacuum analyse')
    con.close()

    return df_records

def df_colors() -> pd.DataFrame:

    con = duckdb.connect('C:/Dados/neo4j/src/duck_db/db_local.duckdb')
    path_files = 'C:/Dados/dbt/bucket/_folha/*.parquet'
    q=f"""
    with
        v__selected as (
            select 
                *
                , (
                    year(
                        strptime(DT_INI_VIGENCIA::VARCHAR, '%Y-%m-%d %H:%M:%S')
                    ) * 100 + month(
                        strptime(DT_INI_VIGENCIA::VARCHAR, '%Y-%m-%d %H:%M:%S')
                    )
                ) as DT_VIGENCIA 
            from '{path_files}'
        ),
        
        v__transform as(            
            select 
                distinct               
                replace( trim(string_split(NM_CARGO, ' ')[1]) ,'.','') AS position_flag		
            from v__selected
            where 1=1
            and DT_VIGENCIA = 202510
            and LEFT(trim(NM_REGIONAL),3) = 'RSI'
            and TRIM(NM_CIDADE) = 'CAMPINAS'
        )    
        
        select		
            position_flag
            , '#' || lpad(hex(floor(random() * 16777215)::int), 6, '0') AS color_code
            , count(*) as tt
        from v__transform
        group by all
        order by 2 desc
    """
    df = con.execute(q).fetch_df()
    df_colors = df.to_dict("records")

    con.execute('vacuum analyse')
    con.close()

    return df_colors