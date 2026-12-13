import psycopg2
from psycopg2.extras import RealDictCursor
from config import postgres_config

class DatabaseConnection():
    # Modela la conexion con la base de datos.

    def get_connection(self):
        # Obtiene la conexion con la base de datos.

        connection = psycopg2.connect(
            host= postgres_config.HOST,
            port= postgres_config.PORT,
            dbname= postgres_config.DATABASE_NAME,
            user= postgres_config.USER,
            password= postgres_config.PASSWORD_POSTGRES,
            cursor_factory= RealDictCursor,
        )
        return connection

    def initialize_data_base(self):
        # Inicializa la base de datos.
        connection = None
        cursor = None

        try:
            connection = self.get_connection()
            cursor = connection.cursor()

            # Creación de la tabla transacciones
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id_transaction INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    type_of_movement TEXT NOT NULL CHECK (type_of_movement IN ('ingreso', 'egreso')),
                    amount NUMERIC(12,2) NOT NULL CHECK (amount > 0),
                    category TEXT NOT NULL,
                    description TEXT,
                    datetime TIMESTAMP NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_transactions_datetime ON transactions (datetime);
                CREATE INDEX IF NOT EXISTS idx_transactions_category ON transactions (category);
            """)

            # Creación de la tabla presupuestos
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS budgets (
                    id_budget INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    category TEXT NOT NULL,
                    monthly_limit NUMERIC(12,2) NOT NULL CHECK (monthly_limit > 0),
                    period TEXT NOT NULL,
                    CONSTRAINT uq_budgets_category_period UNIQUE (category, period)
                );
                CREATE INDEX IF NOT EXISTS idx_budgets_period ON budgets (period);
            """)
            connection.commit()

        except psycopg2.Error as error:
            if connection is not None:
                connection.rollback()
            raise error  # Recomendado para no ocultar el fallo al iniciar la app

        finally:
            if cursor is not None:
                cursor.close()
            if connection is not None:
                connection.close()
            